from docx import Document

# Create a new Word document
doc = Document()

# Title
doc.add_heading('Software Requirements Specification (SRS) for Kimoh-Shop', level=1)

# Version info
doc.add_heading('Version 1.0 (Draft)', level=2)

# Table of Contents
doc.add_heading('Table of Contents', level=2)
toc = [
    "1. Introduction",
    "   1.1 Purpose",
    "   1.2 Document Conventions",
    "   1.3 Intended Audience and Reading Suggestions",
    "   1.4 Project Scope",
    "   1.5 References",
    "2. Overall Description",
    "   2.1 Product Perspective",
    "   2.2 Product Features",
    "   2.3 User Classes and Characteristics",
    "   2.4 Operating Environment",
    "   2.5 Design and Implementation Constraints",
    "   2.6 User Documentation",
    "   2.7 Assumptions and Dependencies",
    "3. System Features",
    "4. External Interface Requirements",
    "5. Non-Functional Requirements",
    "6. Other Requirements",
    "7. Appendices"
]

for item in toc:
    doc.add_paragraph(item, style='List Bullet')

# Section 1: Introduction
doc.add_heading('1. Introduction', level=2)

doc.add_heading('1.1 Purpose', level=3)
doc.add_paragraph(
    "This document specifies the software requirements for the Kimoh-Shop e-commerce "
    "platform. The system aims to deliver a seamless, secure, and engaging online shopping "
    "experience."
)

doc.add_heading('1.2 Document Conventions', level=3)
doc.add_paragraph(
    "Key features are organized by priority (High, Medium, Low). Requirements follow a unique "
    "numbering system (e.g., REQ-1, REQ-2)."
)

doc.add_heading('1.3 Intended Audience and Reading Suggestions', level=3)
doc.add_paragraph(
    "This document is intended for developers, testers, project managers, and stakeholders. "
    "Developers should focus on sections 3–5, while stakeholders may prioritize sections 1 and 2."
)

doc.add_heading('1.4 Project Scope', level=3)
doc.add_paragraph(
    "Kimoh-Shop will serve as an e-commerce platform offering product browsing, purchasing, "
    "and management tools for both customers and administrators."
)

doc.add_heading('1.5 References', level=3)
doc.add_paragraph("Refer to the attached feature document for further details.")

# Section 2: Overall Description
doc.add_heading('2. Overall Description', level=2)

doc.add_heading('2.1 Product Perspective', level=3)
doc.add_paragraph(
    "The platform integrates a front-end user experience with a robust back-end system for product "
    "and order management."
)

doc.add_heading('2.2 Product Features', level=3)
doc.add_paragraph(
    "Major features include:\n"
    "- Account Management\n"
    "- Product Catalog\n"
    "- Checkout Process\n"
    "- Admin Tools"
)

doc.add_heading('2.3 User Classes and Characteristics', level=3)
doc.add_paragraph(
    "- Customers: Can browse products, add items to the cart, and complete purchases.\n"
    "- Administrators: Manage inventory, process orders, and view analytics."
)

doc.add_heading('2.4 Operating Environment', level=3)
doc.add_paragraph(
    "Runs on cloud-based infrastructure, accessible via web browsers and mobile devices."
)

doc.add_heading('2.5 Design and Implementation Constraints', level=3)
doc.add_paragraph(
    "Must comply with PCI DSS standards for payment security."
)

doc.add_heading('2.6 User Documentation', level=3)
doc.add_paragraph(
    "Includes user guides, FAQ sections, and live chat support."
)

doc.add_heading('2.7 Assumptions and Dependencies', level=3)
doc.add_paragraph(
    "Depends on external payment gateways and third-party hosting services."
)

# Section 3: System Features (Example for Feature 1)
doc.add_heading('3. System Features', level=2)

doc.add_heading('3.1 User Account Management', level=3)
doc.add_paragraph("Priority: High")
doc.add_paragraph(
    "Functional Requirements:\n"
    "REQ-1: Users can register, log in, and recover passwords securely.\n"
    "REQ-2: Two-factor authentication should be supported."
)

# Section 4: External Interface Requirements
doc.add_heading('4. External Interface Requirements', level=2)
doc.add_heading('4.1 User Interfaces', level=3)
doc.add_paragraph("User-friendly web interface optimized for mobile and desktop.")

doc.add_heading('4.2 Hardware Interfaces', level=3)
doc.add_paragraph("No specialized hardware requirements.")

doc.add_heading('4.3 Software Interfaces', level=3)
doc.add_paragraph("Integration with third-party payment gateways.")

doc.add_heading('4.4 Communications Interfaces', level=3)
doc.add_paragraph("Standard HTTPS protocol for secure communication.")

# Section 5: Non-Functional Requirements
doc.add_heading('5. Non-Functional Requirements', level=2)
doc.add_heading('5.1 Performance Requirements', level=3)
doc.add_paragraph("System must load pages in under 3 seconds.")

doc.add_heading('5.2 Security Requirements', level=3)
doc.add_paragraph("Use encryption for all sensitive data.")

doc.add_heading('5.3 Usability Requirements', level=3)
doc.add_paragraph("Accessible across modern browsers and devices.")

# Save the document
file_path = "/mnt/data/Kimoh_SRS.docx"
doc.save(file_path)
file_path
