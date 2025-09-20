from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Innovatech Solutions', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(5)

    def chapter_body(self, body):
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 10, body)
        self.ln()

    def section_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(2)

pdf = PDF()
pdf.add_page()

# Company Overview
pdf.chapter_title('Company Overview')
pdf.chapter_body(
    "Innovatech Solutions is a forward-thinking technology company founded in 2020 by a group of passionate AI researchers. "
    "Our mission is to provide innovative AI-powered solutions for everyday problems, making life simpler, more efficient, and secure. "
    "We are located in the heart of Silicon Valley, San Francisco, CA."
)

# About Us
pdf.chapter_title('About Us')
pdf.chapter_body(
    f"We are a dedicated team of approximately 150 employees, including world-class engineers, researchers, and designers. "
    f"Our office is open from 9 AM to 6 PM, Monday to Friday."
)

# Our Products
pdf.chapter_title('Our Products')

pdf.section_title('Athena AI')
pdf.chapter_body("A personal assistant designed to manage your daily tasks, appointments, and reminders seamlessly. Athena AI integrates with all your devices to provide a unified experience.")

pdf.section_title('Helios')
pdf.chapter_body("A smart home system that intelligently optimizes energy consumption. Helios learns your habits and adjusts lighting, heating, and cooling to save you money and reduce your carbon footprint.")

pdf.section_title('Ares')
pdf.chapter_body("An advanced security system that uses facial recognition and real-time threat detection to keep your home or business safe. Ares provides peace of mind with its state-of-the-art security features.")

# Our Services
pdf.chapter_title('Our Services')

pdf.section_title('AI Consulting')
pdf.chapter_body("We provide expert consulting services to help businesses leverage the power of AI. Our team will work with you to identify opportunities and develop a roadmap for AI integration.")

pdf.section_title('Custom AI Model Development')
pdf.chapter_body("We specialize in creating custom AI models tailored to your specific needs. Whether it's natural language processing, computer vision, or predictive analytics, we can build a solution for you.")

pdf.section_title('AI Integration Services')
pdf.chapter_body("Our team can help you integrate AI into your existing systems and workflows. We ensure a seamless transition and provide ongoing support to maximize the benefits of AI.")

# Project Highlights
pdf.chapter_title('Project Highlights')
pdf.chapter_body(f"We have successfully completed over 50 projects for clients across various industries.")

pdf.section_title('Project Phoenix (Ongoing)')
pdf.chapter_body("Developing a next-generation AI for personalized education. This project aims to create an adaptive learning platform that caters to individual student needs.")

pdf.section_title('Project Chimera (Completed)')
pdf.chapter_body("Deployed a nationwide smart grid optimization system. This system has helped reduce energy waste by 15% and improve grid stability.")

pdf.section_title('Project Griffin (Internal)')
pdf.chapter_body("Researching the applications of quantum machine learning for complex problem-solving. This internal project is pushing the boundaries of what's possible with AI.")

# Contact Information
pdf.chapter_title('Contact Information')
pdf.chapter_body(
    "For any inquiries, please feel free to contact us:\n"
    "Main Office: +1 (123) 456-7890\n"
    "Support: +1 (123) 456-7891\n"
    "Email: contact@innovatech.solutions\n"
    "Website: www.innovatech.solutions\n"
    "Instagram: @InnovatechAI"
)

pdf.output('Innovatech_Solutions.pdf')
