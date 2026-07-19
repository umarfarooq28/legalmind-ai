from fpdf import FPDF
import os

def write_lines(pdf, content):
    for text, style in content:
        if style == "bold":
            pdf.set_font("Helvetica", "B", 11)
        else:
            pdf.set_font("Helvetica", size=11)
        # ✅ replace all special characters before writing
        safe_text = (text
            .replace('\u2014', '-')
            .replace('\u2013', '-')
            .replace('\u2018', "'")
            .replace('\u2019', "'")
            .replace('\u201c', '"')
            .replace('\u201d', '"')
            .replace('\u2026', '...')
            .replace('\u00a0', ' ')   # non-breaking space
        )
        pdf.multi_cell(0, 8, safe_text)

def create_contract():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, "SERVICE AGREEMENT CONTRACT", ln=True, align="C")
    pdf.ln(5)

    content = [
        ("PARTIES:", "bold"),
        ("This Service Agreement is entered into between TechCorp Solutions Pvt Ltd", "normal"),
        ("(Service Provider) and LegalAI Enterprises Ltd (Client).", "normal"),
        ("", "normal"),
        ("1. SCOPE OF SERVICES:", "bold"),
        ("The Service Provider agrees to deliver AI-powered document analysis software.", "normal"),
        ("Services include system integration, training, and 24/7 technical support.", "normal"),
        ("Project duration is 12 months starting from the date of signing.", "normal"),
        ("", "normal"),
        ("2. PAYMENT TERMS:", "bold"),
        ("Total contract value is INR 25,00,000 (Twenty Five Lakhs).", "normal"),
        ("Payment schedule: 30% advance, 40% at midpoint, 30% on completion.", "normal"),
        ("Late payments attract 2% interest per month after 30 day grace period.", "normal"),
        ("", "normal"),
        ("3. INDEMNIFICATION:", "bold"),
        ("Service Provider shall indemnify Client against all third party claims.", "normal"),
        ("Indemnification covers intellectual property infringement claims only.", "normal"),
        ("Maximum liability is capped at total contract value.", "normal"),
        ("", "normal"),
        ("4. CONFIDENTIALITY:", "bold"),
        ("Both parties agree to maintain strict confidentiality of shared information.", "normal"),
        ("Confidentiality obligations survive termination for a period of 3 years.", "normal"),
        ("Neither party shall disclose proprietary information to third parties.", "normal"),
        ("", "normal"),
        ("5. TERMINATION:", "bold"),
        ("Either party may terminate with 30 days written notice.", "normal"),
        ("Immediate termination allowed in case of material breach of contract.", "normal"),
        ("On termination, all deliverables and payments become due immediately.", "normal"),
        ("", "normal"),
        ("6. DISPUTE RESOLUTION:", "bold"),
        ("Disputes shall be resolved through arbitration in Mumbai, Maharashtra.", "normal"),
        ("Governing law is the Indian Arbitration and Conciliation Act 1996.", "normal"),
        ("", "normal"),
        ("SIGNATURES:", "bold"),
        ("Service Provider: ___________________  Date: __________", "normal"),
        ("Client:           ___________________  Date: __________", "normal"),
    ]

    write_lines(pdf, content)
    pdf.output("Documents/sample_contract.pdf")
    print("sample_contract.pdf created")


def create_hr_policy():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, "EMPLOYEE HR POLICY DOCUMENT", ln=True, align="C")
    pdf.set_font("Helvetica", size=10)
    pdf.cell(0, 8, "LegalAI Enterprises Ltd - Version 2.1 - 2024", ln=True, align="C")
    pdf.ln(5)

    content = [
        ("1. LEAVE POLICY:", "bold"),
        ("Annual Leave: Every employee is entitled to 24 days paid annual leave per year.", "normal"),
        ("Sick Leave: 12 days paid sick leave per year with medical certificate required.", "normal"),
        ("Maternity Leave: 26 weeks paid maternity leave as per Maternity Benefit Act.", "normal"),
        ("Paternity Leave: 5 days paid paternity leave within 6 months of childbirth.", "normal"),
        ("Carry forward maximum of 30 days annual leave to next calendar year.", "normal"),
        ("", "normal"),
        ("2. WORKING HOURS:", "bold"),
        ("Standard working hours are 9:00 AM to 6:00 PM Monday to Friday.", "normal"),
        ("Lunch break of 1 hour between 1:00 PM and 2:00 PM.", "normal"),
        ("Overtime work requires prior written approval from department manager.", "normal"),
        ("Remote work allowed up to 2 days per week with manager approval.", "normal"),
        ("", "normal"),
        ("3. CODE OF CONDUCT:", "bold"),
        ("All employees must maintain professional behaviour at all times.", "normal"),
        ("Harassment of any form is strictly prohibited and grounds for termination.", "normal"),
        ("Employees must declare conflicts of interest immediately to HR department.", "normal"),
        ("Use of company resources for personal gain is strictly prohibited.", "normal"),
        ("", "normal"),
        ("4. PERFORMANCE REVIEW:", "bold"),
        ("Annual performance appraisals conducted in December each year.", "normal"),
        ("Mid-year review conducted in June to assess goal progress.", "normal"),
        ("Performance ratings: Outstanding, Exceeds Expectations, Meets Expectations.", "normal"),
        ("Salary increments based on performance rating and company profitability.", "normal"),
        ("", "normal"),
        ("5. GRIEVANCE REDRESSAL:", "bold"),
        ("Employees may raise grievances through the HR portal within 30 days.", "normal"),
        ("HR will acknowledge grievance within 3 working days of submission.", "normal"),
        ("Resolution timeline is 30 working days from date of acknowledgement.", "normal"),
        ("Escalation to senior management if not resolved within timeline.", "normal"),
        ("", "normal"),
        ("6. TERMINATION POLICY:", "bold"),
        ("Notice period for employees below manager level is 30 days.", "normal"),
        ("Notice period for manager and above is 60 days.", "normal"),
        ("Company may terminate immediately for gross misconduct without notice.", "normal"),
        ("Full and final settlement processed within 45 days of last working day.", "normal"),
    ]

    write_lines(pdf, content)
    pdf.output("Documents/sample_hr_policy.pdf")
    print("sample_hr_policy.pdf created")


def create_compliance_doc():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, "GDPR COMPLIANCE POLICY", ln=True, align="C")
    pdf.set_font("Helvetica", size=10)
    pdf.cell(0, 8, "Data Protection and Privacy Policy - 2024", ln=True, align="C")
    pdf.ln(5)

    content = [
        ("1. DATA COLLECTION:", "bold"),
        ("We collect only data that is necessary for stated business purposes.", "normal"),
        ("Personal data includes name, email, phone number and IP address.", "normal"),
        ("Data collection requires explicit consent from the data subject.", "normal"),
        ("Children under 16 require parental consent for data collection.", "normal"),
        ("", "normal"),
        ("2. DATA STORAGE AND SECURITY:", "bold"),
        ("All personal data stored on encrypted servers within European Union.", "normal"),
        ("AES-256 encryption used for data at rest and in transit.", "normal"),
        ("Access to personal data restricted to authorised personnel only.", "normal"),
        ("Regular security audits conducted every 6 months.", "normal"),
        ("Data breach notification to authorities within 72 hours of discovery.", "normal"),
        ("", "normal"),
        ("3. DATA SUBJECT RIGHTS:", "bold"),
        ("Right to Access: Users can request copy of their personal data.", "normal"),
        ("Right to Erasure: Users can request deletion of their data.", "normal"),
        ("Right to Portability: Users can request data in machine readable format.", "normal"),
        ("Right to Rectification: Users can correct inaccurate personal data.", "normal"),
        ("Right to Object: Users can object to processing of their data.", "normal"),
        ("", "normal"),
        ("4. DATA RETENTION:", "bold"),
        ("Customer data retained for 7 years after last transaction.", "normal"),
        ("Employee data retained for 5 years after employment ends.", "normal"),
        ("Marketing data deleted within 2 years if no engagement.", "normal"),
        ("Backup data purged within 90 days after primary deletion.", "normal"),
        ("", "normal"),
        ("5. THIRD PARTY SHARING:", "bold"),
        ("Personal data shared only with processors under Data Processing Agreement.", "normal"),
        ("No personal data sold or rented to third parties under any circumstances.", "normal"),
        ("International transfers require Standard Contractual Clauses.", "normal"),
        ("", "normal"),
        ("6. DATA PROTECTION OFFICER:", "bold"),
        ("DPO contact: dpo@legalai.com", "normal"),
        ("DPO available Monday to Friday 9 AM to 5 PM GMT.", "normal"),
        ("All data protection queries must be directed to DPO.", "normal"),
        ("Annual training mandatory for all staff handling personal data.", "normal"),
    ]

    write_lines(pdf, content)
    pdf.output("Documents/sample_compliance.pdf")
    print("sample_compliance.pdf created")


if __name__ == "__main__":
    os.makedirs("Documents", exist_ok=True)
    create_contract()
    create_hr_policy()
    create_compliance_doc()
    print("\nAll 3 sample PDFs created in Documents/ folder")