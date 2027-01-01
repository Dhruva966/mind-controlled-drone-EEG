"""Build an additive native KiCad LED draft, preserving the saved baseline."""
from pathlib import Path
import re, shutil, uuid
BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'led-indicators-r1'
UID=lambda:str(uuid.uuid4())
def block(text,start):
    depth=0; quoted=False; escaped=False
    for i in range(start,len(text)):
        c=text[i]
        if quoted:
            if escaped:escaped=False
            elif c=='\\':escaped=True
            elif c=='"':quoted=False
        elif c=='"':quoted=True
        elif c=='(':depth+=1
        elif c==')':
            depth-=1
            if depth==0:return text[start:i+1],i+1
    raise ValueError('Unbalanced KiCad source')
s=(BASE/'FlightController.kicad_sch').read_text()
assert '(lib_id "Device:LED")' not in s
root=re.search(r'\(uuid "([^"]+)"\)',s).group(1)
refs=re.findall(r'\(property "Reference" "([^"]+)"',s)
assert not any(re.fullmatch(r'D[1-8]',r) for r in refs)
assert max(int(r[1:]) for r in refs if re.fullmatch(r'R\d+',r))==4
lib=Path('/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols/Device.kicad_sym').read_text()
led,_=block(lib,lib.index('(symbol "LED"'))
led=led.replace('(symbol "LED"','(symbol "Device:LED"',1)
a=s.index('(lib_symbols');_,end=block(s,a)
s=s[:end-1]+led+'\n'+s[end-1:]
s=s.replace('(paper "A4")','(paper "A3")',1)
new=[]
def prop(name,value,x,y,hide=False):
    return f'(property "{name}" "{value}" (at {x:.4f} {y:.4f} 0)'+(' (hide yes)' if hide else '')+' (effects (font (size 1.0 1.0)) (justify left)))'
def component(kind,ref,value,fp,x,y,rotation):
    new.append(f'''(symbol (lib_id "Device:{kind}") (at {x} {y} {rotation}) (unit 1)
    (in_bom yes) (on_board yes) (dnp no) (uuid "{UID()}")
    {prop('Reference',ref,x+4,y-1.5)} {prop('Value',value,x+4,y+1.5)}
    {prop('Footprint',fp,x,y,True)} {prop('Datasheet','',x,y,True)}
    {prop('Design_Status','DRAFT: exact LED and drive circuit pending',x,y,True)}
    (pin "1" (uuid "{UID()}")) (pin "2" (uuid "{UID()}"))
    (instances (project "FlightController" (path "/{root}" (reference "{ref}") (unit 1)))))''')
def wire(x1,y1,x2,y2):
    new.append(f'(wire (pts (xy {x1:.4f} {y1:.4f}) (xy {x2:.4f} {y2:.4f})) (stroke (width 0) (type default)) (uuid "{UID()}"))')
def label(name,x,y):
    new.append(f'(label "{name}" (at {x:.4f} {y:.4f} 0) (effects (font (size 1.0 1.0)) (justify left bottom)) (uuid "{UID()}"))')
def note(text,x,y,size=1.27):
    text=text.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
    new.append(f'(text "{text}" (at {x} {y} 0) (effects (font (size {size} {size})) (justify left top)) (uuid "{UID()}"))')
note('STATUS INDICATORS - DRAFT / 8 LEDs total',254.0,30.48,1.6)
note('4 green: normal operation. 4 red: issue / landed (requested).\nFirmware state rules and brightness to be defined later.\nBank drive circuitry and processor pins NOT YET ASSIGNED.',254.0,38.1)
for bank,color,cy,offset in [('GREEN','GREEN',76.2,0),('RED','RED',139.7,4)]:
    bus=cy-26.67
    for j in range(4):
        x=266.7+j*33.02
        n=offset+j+1
        component('R',f'R{n+4}','1k DRAFT','Resistor_SMD:R_0603_1608Metric',x,cy-15.24,0)
        component('LED',f'D{n}',f'LED_{color}','LED_SMD:LED_0805_2012Metric',x,cy,90)
        wire(x,cy-11.43,x,cy-3.81)
        wire(x,cy-19.05,x,bus)
        wire(x,cy+3.81,x,cy+8.89)
        label('GND',x,cy+8.89)
        label(f'LED_{bank}_BANK_DRIVE',x,bus)
    note(f'{color}: four branches, one 1k resistor per LED',254.0,cy+16.51)
note('Provisional: 3.3 V bank drive; 0805 LED footprints.\nExact LED ordering codes / forward voltages / visibility TBD.\nDo not connect a four-LED bank directly to a processor pin\nuntil its output-current / voltage limits are checked.\nExternal driver stage may be required. PCB placement deferred.',254.0,172.72)
s=s.rstrip();assert s.endswith(')')
s=s[:-1]+'\n'+'\n'.join(new)+'\n)\n'
OUT.mkdir(exist_ok=True)
for name in ['FlightController.kicad_pro','FlightController.kicad_pcb','sym-lib-table']:
    shutil.copy2(BASE/name,OUT/name)
shutil.copytree(BASE/'Libraries',OUT/'Libraries',dirs_exist_ok=True)
(OUT/'FlightController.kicad_sch').write_text(s)
print('Built',OUT/'FlightController.kicad_sch')
