"""Import the draft schematic netlist into the selected mechanical PCB.

This creates a separate connected draft; it never overwrites the mechanical source.
KiCad's own CLI remains the authority for ERC/DRC and manufacturing release.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import pcbnew

ROOT = Path(__file__).resolve().parents[2]
SCHEMATIC_NETLIST = ROOT / "hardware/schematic-draft/netlist.xml"
MECHANICAL_PCB = ROOT / "hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-selected-v1.kicad_pcb"
OUT = ROOT / "hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-connected.kicad_pcb"
FP_ROOT = Path("/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints")

# Coordinates are a first connected placement pass inside the selected 108 x 92 mm outline.
PLACEMENT = {
    # Power input / buck block
    "F1": (68, 12), "D1": (77, 12), "D2": (86, 17), "C1": (80, 24),
    "C2": (85, 24), "C3": (80, 31), "D3": (70, 36), "L1": (88, 36),
    "R23": (74, 40), "R24": (76, 42),
    "C4": (97, 30), "C5": (97, 35), "C6": (97, 40), "R1": (82, 43),
    "R2": (84, 47),
    # ESP32 crystal, reset/boot, and USB service
    "Y1": (34, 22), "L4": (36, 27), "C7": (30, 23), "C8": (30, 27), "R3": (47, 32),
    "C9": (42, 27), "SW1": (34, 13), "R4": (45, 38), "SW2": (49, 13),
    "R5": (48, 40), "R6": (48, 45), "R7": (50, 76), "R8": (55, 76),
    "U6": (45, 75),
    "J6": (56, 83), "J7": (62, 83),
    # W5500 clock, decoupling, and MagJack interface
    "Y2": (66, 22), "C10": (52, 22), "C11": (56, 22), "C12": (64, 41),
    "C13": (69, 41), "C14": (72, 23), "C15": (72, 28), "R9": (54, 43),
    "R10": (66, 33), "R11": (31, 50), "R12": (31, 55), "R13": (40, 38),
    "R14": (40, 43), "C16": (34, 38), "C17": (34, 43),
    "R25": (70, 47), "R26": (76, 47), "R27": (31, 44), "C25": (37, 48), "C26": (26, 53),
    "L3": (60, 18), "C21": (22, 62), "C22": (49, 24), "C23": (49, 29),
    # Two independent pulse shapers and relay drivers
    "R15": (31, 65), "C18": (35, 65), "R16": (44, 65), "C19": (48, 65),
    "R17": (53, 62), "R18": (56, 67), "R19": (62, 62), "R20": (65, 67),
    "D4": (71, 53), "D5": (71, 70), "R21": (30, 61), "R22": (48, 61),
    # Reset supervisor
    "U5": (51, 52), "C24": (54, 49),
}
MOVE_EXISTING = {"U4": (79, 36)}


def main() -> None:
    if not SCHEMATIC_NETLIST.exists():
        raise SystemExit(f"Missing schematic netlist: {SCHEMATIC_NETLIST}")
    if not MECHANICAL_PCB.exists():
        raise SystemExit(f"Missing mechanical PCB: {MECHANICAL_PCB}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    board = pcbnew.LoadBoard(str(MECHANICAL_PCB))
    if board is None:
        raise SystemExit("KiCad could not load the selected mechanical PCB")

    xml = ET.parse(SCHEMATIC_NETLIST).getroot()
    components = {c.get("ref"): c for c in xml.findall(".//components/comp")}
    instances = {f.GetReference(): f for f in board.GetFootprints()}

    # Match existing footprints by reference. Values come from the schematic source.
    for ref, comp in components.items():
        if ref.startswith("#"):
            continue
        fp_id = comp.findtext("footprint", "")
        if ref in instances:
            footprint = instances[ref]
            if fp_id and footprint.GetFPID().GetUniStringLibItemName() != fp_id.split(":", 1)[1]:
                raise SystemExit(
                    f"Footprint mismatch {ref}: PCB={footprint.GetFPID().GetUniStringLibItemName()} schematic={fp_id}"
                )
            footprint.SetValue(comp.findtext("value", ""))
            if ref in MOVE_EXISTING:
                x, y = MOVE_EXISTING[ref]
                footprint.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
            continue
        if not fp_id:
            raise SystemExit(f"No footprint assigned: {ref} / {comp.findtext('value', '')}")
        lib, name = fp_id.split(":", 1)
        footprint = pcbnew.FootprintLoad(str(FP_ROOT / f"{lib}.pretty"), name)
        if footprint is None:
            raise SystemExit(f"Footprint not found in installed KiCad libraries: {fp_id}")
        footprint.SetReference(ref)
        footprint.SetValue(comp.findtext("value", ""))
        footprint.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(PLACEMENT[ref][0]), pcbnew.FromMM(PLACEMENT[ref][1])))
        footprint.SetOrientationDegrees(0)
        footprint.Value().SetVisible(False)
        if ref in {"U6", "R24"}:
            footprint.Reference().SetVisible(False)
        board.Add(footprint)
        instances[ref] = footprint

    def is_unconnected(net_name: str) -> bool:
        return net_name.lstrip("/").startswith("unconnected-")

    nets = {}
    for net_element in xml.findall(".//nets/net"):
        name = net_element.get("name", "")
        if is_unconnected(name):
            continue
        name = name[1:] if name.startswith("/") else name
        if not name:
            continue
        net = pcbnew.NETINFO_ITEM(board, name)
        board.Add(net)
        nets[name] = net

    node_map = {}
    for net_element in xml.findall(".//nets/net"):
        net_name = net_element.get("name", "")
        if is_unconnected(net_name):
            continue
        net_name = net_name[1:] if net_name.startswith("/") else net_name
        for node in net_element.findall("node"):
            node_map[(node.get("ref"), node.get("pin"))] = net_name

    missing_pad_refs = []
    for ref, footprint in instances.items():
        if ref not in components:
            continue
        pads_by_number = {}
        for pad in footprint.Pads():
            pads_by_number.setdefault(pad.GetNumber(), []).append(pad)
        for (node_ref, pin_number), net_name in node_map.items():
            if node_ref != ref:
                continue
            net = nets.get(net_name)
            pads = pads_by_number.get(pin_number, [])
            if not pads:
                missing_pad_refs.append((ref, pin_number, net_name))
                continue
            for pad in pads:
                pad.SetNet(net)
    if missing_pad_refs:
        raise SystemExit(f"Schematic pads absent from board footprints: {missing_pad_refs[:20]}")

    board.SynchronizeNetsAndNetClasses(False)
    pcbnew.SaveBoard(str(OUT), board)
    print(f"Wrote {OUT}")
    print(f"Footprints: {len(board.GetFootprints())}; routed segments: {len(board.GetTracks())}; nets: {len(nets)}")


if __name__ == "__main__":
    main()
