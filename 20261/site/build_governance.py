#!/usr/bin/env python3
"""Render the six governance modules from the single course source.
Requires Python and reportlab. Run from the semester directory:
  python site/build_governance.py
"""
import re, sys, html, json
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Helvetica is a standard PDF font; no font installation needed.
ROOT=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
SRC=Path(sys.argv[2]) if len(sys.argv)>2 else ROOT/'AI_Governance_course_source.txt'
REFS={
7:["Hemang Doshi, AI Governance in Practice (Packt, 2026), chapters 1–3 (course reference).","NIST AI RMF 1.0: https://doi.org/10.6028/NIST.AI.100-1"],
8:["Doshi (2026), chapters 4, 6–8.","EU AI Act (Regulation (EU) 2024/1689): https://eur-lex.europa.eu/eli/reg/2024/1689/oj","NIST AI RMF 1.0: https://doi.org/10.6028/NIST.AI.100-1","NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework","OECD AI Principles: https://www.oecd.org/en/topics/ai-principles.html","ISO/IEC 42001: https://www.iso.org/standard/42001"],
9:["Doshi (2026), chapters 5, 11–13.","ISO/IEC 42001:2023: https://www.iso.org/standard/42001","ISO certification: https://www.iso.org/certification.html"],
10:["Doshi (2026), chapters 9–10.","NIST AI RMF 1.0: https://doi.org/10.6028/NIST.AI.100-1","ISO/IEC 42001: https://www.iso.org/standard/42001"],
11:["Doshi (2026), chapters 14–17.","NIST AI RMF 1.0: https://doi.org/10.6028/NIST.AI.100-1","ISO/IEC 42001: https://www.iso.org/standard/42001"],
12:["IAPP AIGP: https://iapp.org/certify/aigp","PECB ISO/IEC 42001: https://pecb.com/en/education-and-certification-for-individuals/iso-iec-42001","Microsoft PL-300: https://learn.microsoft.com/en-us/credentials/certifications/exams/pl-300/","Microsoft DP-600: https://learn.microsoft.com/en-us/credentials/certifications/exams/dp-600/","DAMA CDMP: https://dama.org/certification/","Databricks certification catalog: https://www.databricks.com/learn/training/certification","ISACA CISA: https://www.isaca.org/credentialing/cisa","ISACA CRISC: https://www.isaca.org/credentialing/crisc","ISACA AAIA: https://www.isaca.org/credentialing/aaia","ISACA AAIR: https://www.isaca.org/credentialing/aair","ISACA AI Fundamentals: https://www.isaca.org/credentialing/artificial-intelligence-fundamentals-certificate","ISO on certification: https://www.iso.org/certification.html"]}
OBJECTIVES={
7:["Explain direction, control and accountability, and distinguish governance, management and operations.","Classify Responsible AI principles separately from the seven organizational governance elements.","Translate a principle into a policy, an operational control, a measurement and independent evidence."],
8:["Distinguish binding regulations, management-system standards, risk frameworks and principles.","Explain the simplified EU AI Act risk model and the significance of actor roles and intended purpose.","Compare the OECD values and NIST AI RMF functions and map overlapping expectations to controls."],
9:["Explain ISO/IEC 42001 clauses 4–10, the reference controls and the Statement of Applicability.","Assign accountability with RACI and distinguish organizational roles, policies, procedures and evidence.","Explain how management-system implementation and certification differ."],
10:["Distinguish impact assessment from risk assessment and apply the relevant areas, steps and risk types.","Analyze and evaluate a risk with an illustrative likelihood-impact matrix, including its limitations.","Choose a treatment, assign ownership and document residual risk in a living register."],
11:["Apply governance checkpoints during the seven lifecycle stages and identify AI security threats.","Describe incident triage, investigation, response, reporting, review and documentation.","Distinguish operational monitoring from independent audit, and test evidence of an effective control."],
12:["Compare BI, data engineering, AI governance and risk/audit career paths.","Distinguish organizational certification, professional credentials and training certificates.","Research suitable credential eligibility, costs, renewal and a practical portfolio plan."]
}
FLOW_TITLES={"Fairness: from principle to real evidence","Four risk assessment and treatment steps","Six steps of incident response","How an audit tests a fairness control","The decision determines the next step","A certification audit assesses the management system","An impact assessment takes seven steps"}
GRID_TITLES={"One map for everything in this course","Four instruments, four jobs","Responsible AI: the desired qualities","A BI degree opens more than one career path"}
def parse():
    mods=[]
    for line in SRC.read_text().splitlines():
        if line.startswith("@@ "):
            n,title,stem,question=line[3:].split("|",3)
            m={"n":int(n),"title":title,"stem":stem,"q":question,"slides":[]};mods.append(m)
        elif line.startswith("## "):
            s={"title":line[3:],"rows":[],"matrix":[]};m["slides"].append(s)
        elif line.startswith("? "): s["lead"]=line[2:]
        elif line.startswith("- "): s["rows"].append(line[2:].split(" | ",1))
        elif line.startswith("^ "): s["matrix"].append(line[2:].split("|"))
        elif line.startswith("~ "): s["notes"]=line[2:]
        elif line.startswith("! "): m["activity"]=line[2:]
    return mods
def paragraph(c,txt,x,top,w,fs,fg,bold=False,leading=None,maxh=None):
    st=ParagraphStyle("p",fontName="Helvetica-Bold" if bold else "Helvetica",fontSize=fs,leading=leading or fs*1.23,textColor=HexColor(fg),spaceAfter=0)
    p=Paragraph(html.escape(txt).replace("\n","<br/>"),st)
    _,h=p.wrap(w,1000)
    if maxh is not None and h>maxh+0.1: raise ValueError(f"Overflow: {txt[:90]} ({h:.1f}>{maxh:.1f})")
    p.drawOn(c,x,top-h);return h
def base(c,bg): c.setFillColor(HexColor(bg));c.rect(0,0,960,540,fill=1,stroke=0)
def rule(c,x,y,w,color): c.setStrokeColor(HexColor(color));c.setLineWidth(1);c.line(x,y,x+w,y)
def foot(c,m,i,count,col,sub):
    rule(c,48,44,864,sub)
    paragraph(c,"University of Petra  |  307307 BI Methods for Generative AI",48,32,720,11,col)
    c.setFont("Helvetica",11);c.setFillColor(HexColor(col));c.drawRightString(912,19,f"Module {m['n']}  /  {i} of {count}")
def slides(m,d,light):
    bg="#F8FAFC" if light else "#15283A";fg="#142B3E" if light else "#F2F6F9";mut="#43596C" if light else "#BFCCD6";acc="#007C79" if light else "#66D2C6";sub="#CED9E0" if light else "#476071"
    p=d/(m["stem"]+("_slides_light.pdf" if light else "_slides.pdf"))
    c=canvas.Canvas(str(p),pagesize=(960,540));c.setTitle(f"Module {m['n']} - {m['title']}")
    count=len(m["slides"])+1
    base(c,bg);c.setFillColor(HexColor(acc));c.rect(48,420,80,8,fill=1,stroke=0)
    paragraph(c,f"MODULE {m['n']}  /  AI GOVERNANCE",48,402,860,20,acc,True)
    h=paragraph(c,m["title"],48,350,850,48,fg,True,55,maxh=170)
    paragraph(c,m["q"],48,350-h-30,820,25,mut,False,32,maxh=100)
    foot(c,m,1,count,mut,sub);c.showPage()
    for i,s in enumerate(m["slides"],2):
        base(c,bg)
        th=paragraph(c,s["title"],48,495,864,32,fg,True,37,maxh=75)
        lh=paragraph(c,s["lead"],48,495-th-9,864,19,mut,False,24,maxh=50)
        top=495-th-9-lh-24
        end=61
        if s["matrix"]:
            mat=s["matrix"];xs=[48,309,510,711,912];height= min(70,(top-end)/len(mat))
            for r,row in enumerate(mat):
                for j,v in enumerate(row):
                    y=top-r*height; x=xs[j];w=xs[j+1]-x
                    if r==0 or j==0: fill="#DDE9EC" if light else "#29465A";tc=fg
                    else:
                        a=int(v);fill={1:"#D8EFDB",2:"#D8EFDB",3:"#D8EFDB",4:"#FBE6AF",6:"#FBE6AF",9:"#F5C9C6"}[a];tc="#162A3A"
                    c.setFillColor(HexColor(fill));c.rect(x,y-height,w-3,height-3,fill=1,stroke=0)
                    paragraph(c,v,x+12,y-10,w-20,19,tc,r==0 or j==0,maxh=height-12)
            paragraph(c,"1–3 Low     4–6 Medium     7–9 High     |     Example: 3 × 3 = 9 (High)",48,top-height*len(mat)-12,864,15,mut,maxh=30)
        elif s["title"] in GRID_TITLES:
            rows=s["rows"]; cw=412; ch=(top-end)/2
            for k,(label,body) in enumerate(rows):
                x=48+(k%2)*452; y=top-(k//2)*ch
                if k>1: rule(c,x,y,cw,sub)
                label_h=paragraph(c,label,x,y-13,cw,24,acc,True,29,maxh=58)
                paragraph(c,body,x,y-13-label_h-9,cw,21,fg,False,27,maxh=ch-22-label_h)
        elif s["title"] in FLOW_TITLES:
            rows=s["rows"];gap=24; cw=(864-gap*(len(rows)-1))/len(rows)
            for k,(label,body) in enumerate(rows):
                x=48+k*(cw+gap);y=top-12
                c.setFillColor(HexColor(acc));c.circle(x+18,y-18,17,fill=1,stroke=0)
                c.setFillColor(HexColor(bg));c.setFont("Helvetica-Bold",17)
                if s["title"] not in {"An impact assessment takes seven steps","Six steps of incident response"}:
                    c.drawCentredString(x+18,y-24,str(k+1))
                if k<len(rows)-1:
                    c.setStrokeColor(HexColor(acc));c.setLineWidth(2);c.line(x+39,y-18,x+cw+gap-6,y-18)
                    c.line(x+cw+gap-6,y-18,x+cw+gap-13,y-12);c.line(x+cw+gap-6,y-18,x+cw+gap-13,y-24)
                hh=paragraph(c,label,x,y-48,cw,20,acc,True,24,maxh=90)
                paragraph(c,body,x,y-48-hh-12,cw,19,fg,False,24,maxh=y-48-hh-12-end)
        else:
            rows=s["rows"];rh=(top-end)/len(rows)
            for k,(label,body) in enumerate(rows):
                y=top-k*rh
                if k: rule(c,48,y,864,sub)
                if rh<64: raise ValueError(f"{s['title']}: row too short {rh}")
                paragraph(c,label,48,y-12,236,19,acc,True,23,maxh=rh-18)
                paragraph(c,body,314,y-10,598,22,fg,False,26,maxh=rh-16)
        foot(c,m,i,count,mut,sub)
        c.showPage()
    c.save()
def notes(m,d):
    out=[f"# Module {m['n']} — {m['title']}","**Course:** 307307 BI Methods for Generative AI · University of Petra · Semester 20261","",f"> {m['q']}","", "## Teaching map","This module belongs to a continuous fictional bank case (LoanAssist). The course uses four categories: principles (what), organizational structure (who), processes and controls (how), and assurance (proof).", "", "## Learning objectives"]
    out.extend("- "+o for o in OBJECTIVES[m["n"]]);out.append("")
    for s in m["slides"]:
        out.extend(["## "+s["title"],"","*"+s["lead"]+"*",""])
        for label,body in s["rows"]:out.append(f"- **{label}:** {body}")
        if s["matrix"]:
            for i,row in enumerate(s["matrix"]):
                out.append("| "+" | ".join(row)+" |")
                if i==0:out.append("| "+" | ".join(["---"]*len(row))+" |")
        out.extend(["", s["notes"],""])
    out.extend(["## Practical activity",m["activity"],"","## Review and discussion","- What problem does this module solve within the overall governance system?","- Explain two distinctions that would prevent ambiguity in practice.","- Apply a concept to LoanAssist, and identify the responsible owner or evidence where relevant.","","## References and further reading",""])
    out.extend("- "+x for x in REFS[m["n"]]);out.extend(["","The fictional bank and examples are teaching illustrations, not actual organizations or legal advice. Check applicable law and current issuer requirements before acting.",""])
    (d/(m["stem"]+"_notes.md")).write_text("\n".join(out),encoding="utf-8")
ACTIVITY_FIELDS={
7:["Purpose, boundaries and accountable owner","Principle 1 and its control","Principle 2 and its control","Principle 3 and its control","Committee and approval workflow"],
8:["Principle / source 1 / control / owner / evidence","Principle / source 2 / control / owner / evidence","Hypothetical EU use: intended purpose and role","Two legal applicability questions"],
9:["Accountable owner and RACI (validation and approval)","Policy and operational procedure","Three inventory fields","Control, evidence and independent reviewer"],
10:["Three possible impacts and affected stakeholders","Risk 1: cause, event, score, treatment and owner","Risk 2: cause, event, score, treatment and owner","Evidence, residual risk and reassessment trigger"],
11:["Immediate containment, severity and owner","Root cause hypothesis and incident record","Reporting check, corrective action and reassessment","Verification by owner and independent audit test"],
12:["Target role and two credentials","Issuer links, eligibility, costs and renewal","Existing skills, gaps and learning milestones","Portfolio project and preparation schedule"]
}
def activity(m,d):
    p=d/(m["stem"]+"_activity.pdf");c=canvas.Canvas(str(p),pagesize=(595,842));c.setTitle(f"Module {m['n']} activity")
    c.setFillColor(HexColor("#142B3E"));c.rect(0,730,595,112,fill=1,stroke=0)
    paragraph(c,f"MODULE {m['n']}  /  CLASS ACTIVITY",40,815,515,13,"#66D2C6",True)
    paragraph(c,m["title"],40,790,515,21,"#FFFFFF",True,25,maxh=55)
    paragraph(c,"University of Petra | 307307 BI Methods for Generative AI",40,710,515,11,"#43596C")
    context="Fictional case: Petra Bank uses LoanAssist to recommend loan decisions. Trained employees make final decisions." if m["n"]<12 else "Think about the role you would like to pursue after graduation and the skills you can demonstrate."
    h=paragraph(c,context,40,680,515,13,"#43596C",leading=17,maxh=50)
    t=680-h-17
    paragraph(c,"Task",40,t,515,18,"#142B3E",True);t-=30
    h=paragraph(c,m["activity"],40,t,515,14,"#142B3E",leading=18,maxh=180)
    y=t-h-25
    fields=ACTIVITY_FIELDS[m["n"]];rh=(y-84)/len(fields)
    for field in fields:
        paragraph(c,field,40,y,515,12,"#007C79",True,15,maxh=30)
        rule(c,40,y-34,515,"#CCD6DC")
        if rh>58:rule(c,40,y-52,515,"#CCD6DC")
        y-=rh
    paragraph(c,"Name / student ID: ____________________________   Date: ______________",40,59,515,11,"#43596C")
    c.showPage();c.save()
def main():
    mods=parse()
    for m in mods:
        d=ROOT/f"Module {m['n']} - {m['title']}"
        d.mkdir(parents=True,exist_ok=True)
        notes(m,d); slides(m,d,False); slides(m,d,True);activity(m,d)
        print(m["n"],len(m["slides"])+1,"slides per theme")
if __name__=="__main__":main()
