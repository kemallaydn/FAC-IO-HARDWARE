from pathlib import Path
import uuid, math
OUT=Path('hardware/schematic-draft/DRAFT-FAC-IO-Ethernet-2relay.kicad_sch')
PROJECT='DRAFT-FAC-IO-Ethernet-2relay'
ROOT=str(uuid.uuid4())

def q(s): return '"'+str(s).replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
def uid(): return str(uuid.uuid4())

def pin(num,name,etype='passive'):
    return (str(num),name,etype)

# Custom symbols use explicit pin numbers/names from the selected manufacturers' packages.
def symbol_def(name, pins, ref='U', value=None, footprint='', datasheet=''):
    # Balanced two-column layout. Origins/endpoints are on 1.27 mm grid.
    left=pins[::2]; right=pins[1::2]
    n=max(len(left),len(right),1)
    top=(n//2)*1.27
    bodyhalf=10.16
    s=[f'(symbol {q(name)} (pin_names (offset 0.5)) (in_bom yes) (on_board yes)',
       f' (property "Reference" {q(ref)} (at 0 {top+3.81:.2f} 0) (effects (font (size 1.27 1.27))))',
       f' (property "Value" {q(value or name.split(":")[-1])} (at 0 {-top-3.81:.2f} 0) (effects (font (size 1.27 1.27))))',
       f' (property "Footprint" {q(footprint)} (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))',
       f' (property "Datasheet" {q(datasheet)} (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))',
       f' (symbol {q(name.split(":")[-1]+"_0_1")} (rectangle (start -10.16 {top+1.27:.2f}) (end 10.16 {-top-1.27:.2f}) (stroke (width 0.254) (type default)) (fill (type background)))']
    for side, arr in [('L',left),('R',right)]:
      for idx,(num,nm,et) in enumerate(arr):
        y=top-idx*1.27
        if side=='L': x=-12.7; ang=0
        else: x=12.7; ang=180
        s.append(f'  (pin {et} line (at {x:.2f} {y:.2f} {ang}) (length 2.54) (name {q(nm)} (effects (font (size 0.95 0.95)))) (number {q(num)} (effects (font (size 0.95 0.95)))))')
    s.append(' )')
    s.append(')')
    return '\n'.join(s)

# Symbol library definitions.
LIB={}
LIB_FP={}
def adddef(name,pins,ref='U',value=None,footprint='',datasheet=''):
    LIB[name]=symbol_def(name,pins,ref,value,footprint,datasheet)
    LIB_FP[name]=footprint

adddef('FAC:ESP32-C3FH4X',[pin(1,'LNA_IN','input'),pin(2,'VDD3P3','power_in'),pin(3,'VDD3P3','power_in'),pin(4,'NC','no_connect'),pin(5,'NC','no_connect'),pin(6,'GPIO2','bidirectional'),pin(7,'CHIP_EN','input'),pin(8,'GPIO3','bidirectional'),pin(9,'MTMS_GPIO4','bidirectional'),pin(10,'MTDI_GPIO5','bidirectional'),pin(11,'VDD3P3_RTC','power_in'),pin(12,'MTCK_GPIO6','bidirectional'),pin(13,'MTDO_GPIO7','bidirectional'),pin(14,'GPIO8','bidirectional'),pin(15,'GPIO9_BOOT','bidirectional'),pin(16,'GPIO10','bidirectional'),pin(17,'VDD3P3_CPU','power_in'),pin(18,'VDD_SPI','power_in'),pin(19,'NC','no_connect'),pin(20,'NC','no_connect'),pin(21,'NC','no_connect'),pin(22,'NC','no_connect'),pin(23,'NC','no_connect'),pin(24,'NC','no_connect'),pin(25,'GPIO18_USB_D-','bidirectional'),pin(26,'GPIO19_USB_D+','bidirectional'),pin(27,'U0RXD','bidirectional'),pin(28,'U0TXD','bidirectional'),pin(29,'XTAL_N','input'),pin(30,'XTAL_P','input'),pin(31,'VDDA','power_in'),pin(32,'VDDA','power_in'),pin(33,'GND','power_in')],value='ESP32-C3FH4X',footprint='Package_DFN_QFN:QFN-32-1EP_5x5mm_P0.5mm_EP3.3x3.3mm',datasheet='https://documentation.espressif.com/esp32-c3_datasheet_en.html')
adddef('FAC:W5500',[pin(1,'TXN','output'),pin(2,'TXP','output'),pin(3,'AGND','power_in'),pin(4,'AVDD','power_in'),pin(5,'RXN','input'),pin(6,'RXP','input'),pin(7,'DNC','no_connect'),pin(8,'AVDD','power_in'),pin(9,'AGND','power_in'),pin(10,'EXRES1','passive'),pin(11,'AVDD','power_in'),pin(12,'NC','no_connect'),pin(13,'NC','no_connect'),pin(14,'AGND','power_in'),pin(15,'AVDD','power_in'),pin(16,'AGND','power_in'),pin(17,'AVDD','power_in'),pin(18,'VBG_NC','no_connect'),pin(19,'AGND','power_in'),pin(20,'TOCAP','passive'),pin(21,'AVDD','power_in'),pin(22,'1V2O','output'),pin(23,'RSVD_GND','input'),pin(24,'SPDLED','output'),pin(25,'LINKLED','output'),pin(26,'DUPLED','output'),pin(27,'ACTLED','output'),pin(28,'VDD','power_in'),pin(29,'GND','power_in'),pin(30,'XI_CLKIN','input'),pin(31,'XO','output'),pin(32,'SCSn','input'),pin(33,'SCLK','input'),pin(34,'MISO','output'),pin(35,'MOSI','input'),pin(36,'INTn','output'),pin(37,'RSTn','input'),pin(38,'RSVD_NC','no_connect'),pin(39,'RSVD_NC','no_connect'),pin(40,'RSVD_NC','no_connect'),pin(41,'RSVD_NC','no_connect'),pin(42,'RSVD_NC','no_connect'),pin(43,'PMODE2','input'),pin(44,'PMODE1','input'),pin(45,'PMODE0','input'),pin(46,'NC','no_connect'),pin(47,'NC','no_connect'),pin(48,'AGND','power_in')],value='W5500',footprint='Package_QFP:LQFP-48_7x7mm_P0.5mm',datasheet='https://docs.wiznet.io/Product/Chip/Ethernet/W5500/datasheet')
adddef('FAC:CD74HC221',[pin(1,'1A_N','input'),pin(2,'1B','input'),pin(3,'1R_N','input'),pin(4,'1Q_N','output'),pin(5,'2Q','output'),pin(6,'2CX','passive'),pin(7,'2RX_CX','passive'),pin(8,'GND','power_in'),pin(9,'2A_N','input'),pin(10,'2B','input'),pin(11,'2R_N','input'),pin(12,'2Q_N','output'),pin(13,'1Q','output'),pin(14,'1CX','passive'),pin(15,'1RX_CX','passive'),pin(16,'VCC','power_in')],value='CD74HC221M96',footprint='Package_SO:SOIC-16_3.9x9.9mm_P1.27mm',datasheet='https://www.ti.com/lit/ds/symlink/cd74hc221.pdf')
adddef('FAC:TPS54302',[pin(1,'GND','power_in'),pin(2,'SW','output'),pin(3,'VIN','power_in'),pin(4,'FB','input'),pin(5,'EN','input'),pin(6,'BOOT','passive')],value='TPS54302DDCR',footprint='Package_TO_SOT_SMD:SOT-23-6',datasheet='https://www.ti.com/lit/ds/symlink/tps54302.pdf')
adddef('FAC:AO3400A',[pin(1,'GATE','input'),pin(2,'SOURCE','passive'),pin(3,'DRAIN','passive')],ref='Q',value='AO3400A',footprint='Package_TO_SOT_SMD:SOT-23-3',datasheet='https://www.aosmd.com/sites/default/files/res/datasheets/AO3400A.pdf')
adddef('FAC:G5V-1',[pin(1,'NC','passive'),pin(2,'COIL_A','passive'),pin(5,'COM','passive'),pin(6,'COM_DUP','passive'),pin(9,'COIL_B','passive'),pin(10,'NO','passive')],ref='K',value='G5V-1-DC3',footprint='Relay_THT:Relay_SPDT_Omron_G5V-1',datasheet='https://omronfs.omron.com/en_US/ecb/products/pdf/en-g5v_1.pdf')
adddef('FAC:HR911105A',[pin(1,'TD+','passive'),pin(2,'TD-','passive'),pin(3,'RD+','passive'),pin(4,'TX_CT','passive'),pin(5,'RX_CT','passive'),pin(6,'RD-','passive'),pin(7,'NC','no_connect'),pin(8,'CHASSIS_GND','passive'),pin(9,'LED_GREEN_A','passive'),pin(10,'LED_GREEN_K','passive'),pin(11,'LED_YELLOW_K','passive'),pin(12,'LED_YELLOW_A','passive'),pin('SH','SHIELD','passive'),pin('SH','SHIELD','passive')],ref='J',value='HR911105A',footprint='Connector_RJ:RJ45_Hanrun_HR911105A_Horizontal',datasheet='https://lcsc.com/datasheet/lcsc_datasheet_Zhongshan-HanRun-Elec-HR911105A_C12074.pdf')
adddef('FAC:USB_C',[pin('A1','GND','passive'),pin('A4','VBUS','passive'),pin('A5','CC1','passive'),pin('A6','D+','passive'),pin('A7','D-','passive'),pin('A8','SBU1','no_connect'),pin('A9','VBUS','passive'),pin('A12','GND','passive'),pin('B1','GND','passive'),pin('B4','VBUS','passive'),pin('B5','CC2','passive'),pin('B6','D+','passive'),pin('B7','D-','passive'),pin('B8','SBU2','no_connect'),pin('B9','VBUS','passive'),pin('B12','GND','passive'),pin('SH','SHIELD','passive')],ref='J',value='Amphenol 124019772112A',footprint='Connector_USB:USB_C_Receptacle_Amphenol_124019772112A',datasheet='https://www.amphenol-cs.com/product/124019772112a.html')
# Generic symbol library devices
adddef('FAC:PWR_FLAG',[pin(1,'PWR_FLAG','power_out')],ref='#FLG',value='PWR_FLAG',footprint='')
adddef('FAC:TLV803E',[pin(1,'GND','power_in'),pin(2,'RESET_N','output'),pin(3,'VDD','power_in')],ref='U',value='TLV803EB29DBZR',footprint='Package_TO_SOT_SMD:SOT-23',datasheet='https://www.ti.com/lit/ds/symlink/tlv803e.pdf')
adddef('FAC:TPD2E2U06',[pin(1,'IO1','passive'),pin(2,'IO2','passive'),pin(3,'GND','power_in')],ref='U',value='TPD2E2U06DCKR',footprint='Package_TO_SOT_SMD:SOT-323_SC-70',datasheet='https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf')
for nm,pins,ref,val,fp in [
 ('R',[pin(1,'1'),pin(2,'2')],'R','R','Resistor_SMD:R_0603_1608Metric'),
 ('C',[pin(1,'1'),pin(2,'2')],'C','C','Capacitor_SMD:C_0603_1608Metric'),
 ('D',[pin(1,'K'),pin(2,'A')],'D','D','Diode_SMD:D_SMA'),
 ('L',[pin(1,'1'),pin(2,'2')],'L','L','Inductor_SMD:L_Coilcraft_XAL5050-XXX'),
 ('XTAL',[pin(1,'1'),pin(2,'2')],'Y','Crystal','Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm'),
 ('SW',[pin(1,'1'),pin(2,'2')],'SW','SW_Push','Button_Switch_THT:SW_PUSH_6mm'),
 ('J2',[pin(1,'+12V'),pin(2,'GND')],'J','Power input','TerminalBlock_RND:TerminalBlock_RND_205-00232_1x02_P5.08mm_Horizontal'),
 ('J2P',[pin(1,'OPEN_COM'),pin(2,'OPEN_NO')],'J','OPEN dry contact','TerminalBlock_RND:TerminalBlock_RND_205-00232_1x02_P5.08mm_Horizontal'),
 ('J2Q',[pin(1,'CLOSE_COM'),pin(2,'CLOSE_NO')],'J','CLOSE dry contact','TerminalBlock_RND:TerminalBlock_RND_205-00232_1x02_P5.08mm_Horizontal'),
 ('RTEST',[pin(1,'TXD'),pin(2,'GND')],'J','UART test','Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical'),
]: adddef('FAC:'+nm,pins,ref,val,fp)

# Component instances: ref,value,lib,footprint,datasheet, position, pins map (pin -> net or NC)
C={}
def comp(ref,val,lib,x,y,connections,footprint=None,datasheet=''):
    C[ref]=dict(ref=ref,val=val,lib=lib,x=round(x/1.27)*1.27,y=round(y/1.27)*1.27,conn=connections,fp=footprint,datasheet=datasheet)

# Power path and 3.3 V buck converter. Values are engineering starting points, not release BOM.
comp('J2','12V DC IN','FAC:J2',70,300,{'1':'+12V_RAW','2':'GND'})
comp('F1','1A fuse (TBD MPN)','FAC:R',100,300,{'1':'+12V_RAW','2':'+12V_FUSED'},'Fuse:Fuse_1206_3216Metric')
comp('D1','SS34 reverse protection','FAC:D',130,300,{'1':'+12V_PROT','2':'+12V_FUSED'},'Diode_SMD:D_SMA')
comp('D2','SMAJ15A TVS','FAC:D',130,320,{'1':'+12V_PROT','2':'GND'},'Diode_SMD:D_SMB')
comp('C1','TDK C3225X7R1H226M250AC 22uF 50V X7R','FAC:C',155,300,{'1':'+12V_PROT','2':'GND'},'Capacitor_SMD:C_1210_3225Metric','https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=C3225X7R1H226M250AC')
comp('C2','100nF 50V X7R','FAC:C',155,320,{'1':'+12V_PROT','2':'GND'})
comp('U4','TPS54302DDCR','FAC:TPS54302',200,300,{'1':'GND','2':'BUCK_SW','3':'+12V_PROT','4':'BUCK_FB','5':'BUCK_EN','6':'BUCK_BOOT'})
comp('R23','100k 1% EN divider top','FAC:R',185,300,{'1':'+12V_PROT','2':'BUCK_EN'})
comp('R24','22k 1% EN divider bottom','FAC:R',185,320,{'1':'BUCK_EN','2':'GND'})
comp('C3','100nF BOOT','FAC:C',200,325,{'1':'BUCK_BOOT','2':'BUCK_SW'})
comp('D3','SS34 catch diode','FAC:D',230,300,{'1':'BUCK_SW','2':'GND'},'Diode_SMD:D_SMA')
comp('L1','10uH shielded','FAC:L',260,300,{'1':'BUCK_SW','2':'+3V3'})
comp('C4','TDK C3225X7R1H226M250AC 22uF 50V X7R','FAC:C',285,300,{'1':'+3V3','2':'GND'},'Capacitor_SMD:C_1210_3225Metric','https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=C3225X7R1H226M250AC')
comp('C5','TDK C3225X7R1H226M250AC 22uF 50V X7R','FAC:C',285,320,{'1':'+3V3','2':'GND'},'Capacitor_SMD:C_1210_3225Metric','https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=C3225X7R1H226M250AC')
comp('C6','100nF 16V','FAC:C',285,340,{'1':'+3V3','2':'GND'})
comp('R1','45.3k 1% FB top','FAC:R',310,300,{'1':'+3V3','2':'BUCK_FB'})
comp('R2','10.0k 1% FB bottom','FAC:R',310,320,{'1':'BUCK_FB','2':'GND'})

# MCU block, ESP32-C3FH4X bare silicon. Pin map per Espressif datasheet.
mc={str(i):'NC' for i in range(1,34)}
mc.update({'1':'NC','2':'+3V3','3':'+3V3','4':'NC','5':'NC','6':'W5500_RST_N','7':'RESET_N','8':'W5500_INT_N','9':'ETH_MOSI','10':'ETH_MISO','11':'+3V3','12':'ETH_SCLK','13':'ETH_CS_N','14':'OPEN_REQ','15':'BOOT_N','16':'CLOSE_REQ','17':'+3V3','18':'+3V3','19':'NC','20':'NC','21':'NC','22':'NC','23':'NC','24':'NC','25':'USB_D-_SOC','26':'USB_D+_SOC','27':'UART_RX_TEST','28':'UART_TX_TEST','29':'ESP_XTAL_N','30':'ESP_XTAL_P','31':'+3V3','32':'+3V3','33':'GND'})
comp('U1','ESP32-C3FH4X','FAC:ESP32-C3FH4X',360,120,mc)
comp('Y1','40MHz crystal, ±10ppm (CL/MPN TBD)','FAC:XTAL',330,210,{'1':'ESP_XTAL_P_SERIES','2':'ESP_XTAL_N'})
comp('L4','24nH XTAL_P series starting option; MPN TBD','FAC:L',325,210,{'1':'ESP_XTAL_P','2':'ESP_XTAL_P_SERIES'},'Inductor_SMD:L_0603_1608Metric')
comp('C7','Crystal load capacitor; derive from CL and layout','FAC:C',300,210,{'1':'ESP_XTAL_P_SERIES','2':'GND'})
comp('C8','Crystal load capacitor; derive from CL and layout','FAC:C',300,230,{'1':'ESP_XTAL_N','2':'GND'})
comp('R3','10k RESET_N pull-up','FAC:R',340,250,{'1':'+3V3','2':'RESET_N'})
comp('C9','1uF reset delay','FAC:C',365,250,{'1':'RESET_N','2':'GND'})
comp('SW1','RESET','FAC:SW',390,250,{'1':'RESET_N','2':'GND'})
comp('R4','10k BOOT pull-up','FAC:R',340,270,{'1':'+3V3','2':'BOOT_N'})
comp('SW2','BOOT','FAC:SW',390,270,{'1':'BOOT_N','2':'GND'})
comp('J6','UART TX test pad','FAC:RTEST',420,245,{'1':'UART_TX_TEST','2':'GND'})
comp('J7','UART RX test pad','FAC:RTEST',445,245,{'1':'UART_RX_TEST','2':'GND'})
comp('R5','22R USB D+','FAC:R',440,210,{'1':'USB_D+','2':'USB_D+_SOC'})
comp('R6','22R USB D-','FAC:R',440,230,{'1':'USB_D-','2':'USB_D-_SOC'})
comp('U6','TPD2E2U06DCKR USB 2.0 ESD array','FAC:TPD2E2U06',460,210,{'1':'USB_D+','2':'USB_D-','3':'GND'})
comp('J5','USB-C service','FAC:USB_C',490,235,{'A1':'GND','A4':'USB_VBUS','A5':'USB_CC1','A6':'USB_D+','A7':'USB_D-','A8':'NC','A9':'USB_VBUS','A12':'GND','B1':'GND','B4':'USB_VBUS','B5':'USB_CC2','B6':'USB_D+','B7':'USB_D-','B8':'NC','B9':'USB_VBUS','B12':'GND','SH':'CHASSIS_GND'})
comp('R7','5.1k CC1','FAC:R',490,280,{'1':'USB_CC1','2':'GND'})
comp('R8','5.1k CC2','FAC:R',515,280,{'1':'USB_CC2','2':'GND'})

# W5500 block. Clock, PHY mode, required analog caps/resistor from WIZnet datasheet.
w={str(i):'NC' for i in range(1,49)}
w.update({'1':'ETH_TDN','2':'ETH_TDP','3':'GND','4':'+3V3A','5':'ETH_RDN_PHY','6':'ETH_RDP_PHY','7':'NC','8':'+3V3A','9':'GND','10':'W5500_EXRES','11':'+3V3A','12':'NC','13':'NC','14':'GND','15':'+3V3A','16':'GND','17':'+3V3A','18':'NC','19':'GND','20':'W5500_TOCAP','21':'+3V3A','22':'W5500_1V2O','23':'GND','24':'NC','25':'W5500_LINKLED','26':'NC','27':'W5500_ACTLED','28':'+3V3','29':'GND','30':'W5500_XI','31':'W5500_XO','32':'ETH_CS_N','33':'ETH_SCLK','34':'ETH_MISO','35':'ETH_MOSI','36':'W5500_INT_N','37':'W5500_RST_N','38':'NC','39':'NC','40':'NC','41':'NC','42':'NC','43':'+3V3','44':'+3V3','45':'+3V3','46':'NC','47':'NC','48':'GND'})
comp('U2','W5500','FAC:W5500',120,205,w)
comp('R9','12.4k 1% EXRES1','FAC:R',155,260,{'1':'W5500_EXRES','2':'GND'})
comp('C10','4.7uF TOCAP','FAC:C',180,260,{'1':'W5500_TOCAP','2':'GND'})
comp('C11','10nF 1V2O','FAC:C',205,260,{'1':'W5500_1V2O','2':'GND'})
comp('C12','100nF W5500 decoupling','FAC:C',230,260,{'1':'+3V3','2':'GND'})
comp('C13','10uF W5500 bulk','FAC:C',255,260,{'1':'+3V3','2':'GND'})
comp('Y2','25MHz crystal','FAC:XTAL',285,260,{'1':'W5500_XO','2':'W5500_XI'})
comp('C14','18pF crystal cap','FAC:C',285,280,{'1':'W5500_XO','2':'GND'})
comp('C15','18pF crystal cap','FAC:C',310,280,{'1':'W5500_XI','2':'GND'})
comp('R10','1M crystal feedback (verify ref)','FAC:R',310,260,{'1':'W5500_XO','2':'W5500_XI'})
comp('J1','HR911105A MagJack','FAC:HR911105A',370,300,{'1':'ETH_TDP','2':'ETH_TDN','3':'ETH_RDP_LINE','4':'ETH_TX_CT','5':'ETH_RX_TERM','6':'ETH_RDN_LINE','7':'NC','8':'CHASSIS_GND','9':'RJ45_LED_GREEN_A','10':'RJ45_LED_GREEN_K','11':'RJ45_LED_YELLOW_K','12':'RJ45_LED_YELLOW_A','SH':'CHASSIS_GND'})
comp('R11','1k LED series','FAC:R',400,300,{'1':'+3V3','2':'RJ45_LED_GREEN_A'})
comp('R12','1k LED series','FAC:R',400,320,{'1':'+3V3','2':'RJ45_LED_YELLOW_A'})
# LED cathodes use the W5500 sink outputs. Verify active LED polarity with the connector approval sheet.
# W5500 LEDs in HR911105A use the return net to the corresponding current sink output.
# We assign green=ACT and yellow=LINK; silkscreen labels remain logical-neutral.
# Direct label on J1 cathode pins is not supported by dual connection map above; use custom nets through w nets (labels on pins).
# patch these pins to associated nets
C['J1']['conn']['10']='W5500_ACTLED'; C['J1']['conn']['11']='W5500_LINKLED'

# WIZnet W5500 + HR911105A separate CTs: RX matching is PHY-side, then 6.8nF isolation;
# TX bias is 49R9 to AVDD, TX_CT gets 10R feed and 22nF bypass. MDI layout still needs review.
comp('R13','49R9 1% RX termination','FAC:R',420,340,{'1':'ETH_RDN_PHY','2':'ETH_RX_TERM'})
comp('R14','49R9 1% RX termination','FAC:R',445,340,{'1':'ETH_RDP_PHY','2':'ETH_RX_TERM'})
comp('C16','6.8nF RX AC coupling','FAC:C',470,340,{'1':'ETH_RDN_PHY','2':'ETH_RDN_LINE'})
comp('C17','6.8nF RX AC coupling','FAC:C',495,340,{'1':'ETH_RDP_PHY','2':'ETH_RDP_LINE'})
comp('C25','10nF RX termination midpoint bypass','FAC:C',520,340,{'1':'ETH_RX_TERM','2':'GND'})
comp('R25','49R9 1% TX bias','FAC:R',420,365,{'1':'ETH_TDN','2':'+3V3A'})
comp('R26','49R9 1% TX bias','FAC:R',445,365,{'1':'ETH_TDP','2':'+3V3A'})
comp('R27','10R TX center-tap feed','FAC:R',470,365,{'1':'+3V3A','2':'ETH_TX_CT'})
comp('C26','22nF TX center-tap bypass','FAC:C',495,365,{'1':'ETH_TX_CT','2':'GND'})

# Timer, two-channel coil driver and relays. Timer RCs remain unverified at 3.3 V.
comp('U3','CD74HC221M96','FAC:CD74HC221',250,120,{'1':'GND','2':'OPEN_REQ','3':'RESET_N','4':'NC','5':'CLOSE_PULSE','6':'CLOSE_CX','7':'CLOSE_RX_CX','8':'GND','9':'GND','10':'CLOSE_REQ','11':'RESET_N','12':'NC','13':'OPEN_PULSE','14':'OPEN_CX','15':'OPEN_RX_CX','16':'+3V3'})
comp('R15','OPEN pulse R (TBD)','FAC:R',280,170,{'1':'+3V3','2':'OPEN_RX_CX'})
comp('C18','OPEN pulse C (TBD)','FAC:C',305,170,{'1':'OPEN_RX_CX','2':'OPEN_CX'})
comp('R16','CLOSE pulse R (TBD)','FAC:R',280,190,{'1':'+3V3','2':'CLOSE_RX_CX'})
comp('C19','CLOSE pulse C (TBD)','FAC:C',305,190,{'1':'CLOSE_RX_CX','2':'CLOSE_CX'})
comp('Q1','AO3400A OPEN','FAC:AO3400A',350,150,{'1':'OPEN_GATE','2':'GND','3':'OPEN_COIL_LOW'})
comp('R17','100R gate','FAC:R',375,150,{'1':'OPEN_PULSE','2':'OPEN_GATE'})
comp('R18','100k gate pulldown','FAC:R',375,170,{'1':'OPEN_GATE','2':'GND'})
comp('Q2','AO3400A CLOSE','FAC:AO3400A',350,200,{'1':'CLOSE_GATE','2':'GND','3':'CLOSE_COIL_LOW'})
comp('R19','100R gate','FAC:R',400,200,{'1':'CLOSE_PULSE','2':'CLOSE_GATE'})
comp('R20','100k gate pulldown','FAC:R',400,220,{'1':'CLOSE_GATE','2':'GND'})
comp('D4','OPEN coil flyback','FAC:D',430,150,{'1':'+3V3','2':'OPEN_COIL_LOW'},'Diode_SMD:D_SOD-123')
comp('D5','CLOSE coil flyback','FAC:D',430,200,{'1':'+3V3','2':'CLOSE_COIL_LOW'},'Diode_SMD:D_SOD-123')
comp('K1','G5V-1-DC3 OPEN','FAC:G5V-1',475,150,{'1':'NC','2':'+3V3','5':'OPEN_COM','6':'OPEN_COM','9':'OPEN_COIL_LOW','10':'OPEN_NO'})
comp('K2','G5V-1-DC3 CLOSE','FAC:G5V-1',475,215,{'1':'NC','2':'+3V3','5':'CLOSE_COM','6':'CLOSE_COM','9':'CLOSE_COIL_LOW','10':'CLOSE_NO'})
comp('J3','OPEN dry contact','FAC:J2P',535,150,{'1':'OPEN_COM','2':'OPEN_NO'})
comp('J4','CLOSE dry contact','FAC:J2Q',535,215,{'1':'CLOSE_COM','2':'CLOSE_NO'})
comp('U5','TLV803ED29DBZR','FAC:TLV803E',550,285,{'1':'GND','2':'RESET_N','3':'+3V3'})
comp('C24','100nF supervisor decoupling','FAC:C',535,300,{'1':'+3V3','2':'GND'})

comp('L3','Ferrite 600R@100MHz AVDD','FAC:L',575,315,{'1':'+3V3','2':'+3V3A'},'Inductor_SMD:L_0603_1608Metric')
comp('C21','1nF 2kV chassis coupling','FAC:C',575,325,{'1':'CHASSIS_GND','2':'GND'})
comp('C22','100nF W5500 AVDD','FAC:C',575,335,{'1':'+3V3A','2':'GND'})
comp('C23','1uF W5500 AVDD','FAC:C',575,345,{'1':'+3V3A','2':'GND'})
comp('R21','100k OPEN request pull-down','FAC:R',575,355,{'1':'OPEN_REQ','2':'GND'})
comp('R22','100k CLOSE request pull-down','FAC:R',575,365,{'1':'CLOSE_REQ','2':'GND'})
comp('#FLG01','PWR_FLAG +12V','FAC:PWR_FLAG',575,325,{'1':'+12V_PROT'})
comp('#FLG02','PWR_FLAG +3V3','FAC:PWR_FLAG',575,345,{'1':'+3V3'})
comp('#FLG03','PWR_FLAG GND','FAC:PWR_FLAG',575,375,{'1':'GND'})
comp('#FLG04','PWR_FLAG AVDD','FAC:PWR_FLAG',575,385,{'1':'+3V3A'})

# Place symbols on a spacious 9x8 grid to keep pin labels from electrically overlapping.
for idx,c in enumerate(C.values()):
    col,row=idx%10,idx//10
    c['x']=round((32+56*col)/1.27)*1.27; c['y']=round((55+45*row)/1.27)*1.27

# Component reference to schematic positions. Each pin has a local net label at its endpoint, or no-connect marker.
# Pre-create symbols selected above plus helper-only types.
# Add symbols not otherwise instantiated for common package aliases (all are unique custom defs already).
# Extract pin lists from the generated library strings at generation time through the instance data.

def make_symbol_instance(c, sheetuuid):
    ref,val,lib,x,y,conn=c['ref'],c['val'],c['lib'],c['x'],c['y'],c['conn']
    # derive exact pin metadata from symbol definition text
    pins=[]
    text=LIB[lib]
    import re
    for m in re.finditer(r'\(pin ([a-z_]+) line \(at (-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?) (\d+)\).*?\(name "(.*?)".*?\(number "(.*?)"',text,re.S):
        pins.append((m.group(6),m.group(2),m.group(3),m.group(5)))
    # keep one pin entry per number; repeated names are allowed only unique numbers.
    if not pins: raise ValueError(f'no pins parsed {lib}')
    symbol_uuid=uid()
    fp=c.get('fp') or LIB_FP.get(lib,'')
    ds=c.get('datasheet','')
    # build property coordinates apart from body. Hide footprint/datasheet fields in editor.
    inst=[f'(symbol (lib_id {q(lib)}) (at {x} {y} 0) (unit 1) (exclude_from_sim no) (in_bom yes) (on_board yes) (dnp no) (uuid {q(symbol_uuid)})',
          f' (property "Reference" {q(ref)} (at {x} {y-4:.2f} 0) (effects (font (size 1.27 1.27))))',
          f' (property "Value" {q(val)} (at {x} {y+4:.2f} 0) (effects (font (size 1.27 1.27))))',
          f' (property "Footprint" {q(fp)} (at {x} {y} 0) (effects (font (size 1.27 1.27)) (hide yes)))',
          f' (property "Datasheet" {q(ds)} (at {x} {y} 0) (effects (font (size 1.27 1.27)) (hide yes)))']
    for num,px,py,pn in pins:
        inst.append(f' (pin {q(num)} (uuid {q(uid())}))')
    inst.append(f' (instances (project {q(PROJECT)} (path {q("/"+sheetuuid)} (reference {q(ref)}) (unit 1))))')
    inst.append(')')
    # Labels/no-connect markers at the physical pin endpoints; local labels join nets globally on this sheet.
    for num,px,py,pn in pins:
        gx=x+float(px); gy=y-float(py) # symbol local Y axis is inverted on schematic
        net=conn.get(num,'NC')
        if net=='NC':
            inst.append(f'(no_connect (at {gx:.2f} {gy:.2f}) (uuid {q(uid())}))')
        else:
            inst.append(f'(label {q(net)} (at {gx:.2f} {gy:.2f} 0) (effects (font (size 0.8 0.8)) (justify left bottom)) (uuid {q(uid())}))')
    return '\n'.join(inst)

# add circuit sections as text annotations
texts=[]
for x,y,t in [(35,22,'FAC-IO ETHERNET / 2 BAĞIMSIZ KURU KONTAK — ELEKTRİK ŞEMASI DRAFT'),(35,42,'Her pine net adıyla bağlantı verildi. Başlıklar blokları gösterir; MDI ve RC kilit noktaları sayfa altındadır.')]:
    texts.append(f'(text {q(t)} (at {x} {y} 0) (effects (font (size 2.0 2.0) (thickness 0.3) (bold yes))) (uuid {q(uid())}))')
texts.append(f'(text {q("DRAFT — not manufacturing release. Verify exact MPN/footprints, power supervisor, W5500-HR911105A MDI, timer RC tolerance and first-article tests.")} (at 35 410 0) (effects (font (size 1.4 1.4))) (uuid {q(uid())}))')

root=[]
root.append('(kicad_sch (version 20250114) (generator "eeschema") (generator_version "10.0")')
root.append(f'(uuid {q(ROOT)}) (paper "A2")')
root.append(f'(title_block (title "FAC-IO Ethernet 2-Relay — Electrical Draft") (date "2026-11-14") (rev "DRAFT-0.1") (company "FAC Access"))')
root.append('(lib_symbols')
for name,definition in LIB.items(): root.append(definition)
root.append(')')
root.extend(texts)
for c in C.values(): root.append(make_symbol_instance(c,ROOT))
root.append(f'(sheet_instances (path "/" (page "1"))) (embedded_fonts no))')
OUT.write_text('\n'.join(root)+'\n')
# Keep the custom library available to the project editor and ERC.
libpath=OUT.parent/'fac_io_draft.kicad_sym'
libpath.write_text('(kicad_symbol_lib (version 20231120) (generator \"kicad_symbol_editor\")\n'+'\n'.join(LIB.values())+'\n)\n')
(OUT.with_suffix('.kicad_pro')).write_text('{}\n')
(OUT.parent/'sym-lib-table').write_text('(sym_lib_table (lib (name \"FAC\") (type \"KiCad\") (uri \"${KIPRJMOD}/fac_io_draft.kicad_sym\") (options \"\") (descr \"FAC IO draft custom symbols\")))\n')
print(OUT)
print('components',len(C),'symbols',len(LIB))
