import tkinter as tk
from tkinter import messagebox, filedialog
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from textwrap import wrap

profile_photo_path = None

def upload_photo():
    global profile_photo_path
    profile_photo_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")]
    )
    messagebox.showinfo("Photo Selected", f"Selected: {profile_photo_path}")

def generate_pdf_resume():
    name = entry_name.get()
    email = entry_email.get()
    phone = entry_phone.get()
    summary = text_summary.get("1.0", tk.END).strip()
    education = text_education.get("1.0", tk.END).strip()
    skills = text_skills.get("1.0", tk.END).strip()
    projects = text_projects.get("1.0", tk.END).strip()
    experience = text_experience.get("1.0", tk.END).strip()
    certificates = text_certificates.get("1.0", tk.END).strip()

    if not name or not email or not phone:
        messagebox.showerror("Missing Info", "Name, Email, and Phone are required!")
        return

    file_name = f"{name}_Resume.pdf"
    c = canvas.Canvas(file_name, pagesize=A4)

    template_advanced(
        c, name, email, phone, summary, education,
        skills, projects, experience, certificates
    )

    c.save()
    messagebox.showinfo("Success", f"PDF resume saved as {file_name}!")

def wrap_text(text, width):
    lines = []
    for line in text.split('\n'):
        lines.extend(wrap(line.strip(), width))
    return lines


# PROFESSIONAL BLACK & WHITE TEMPLATE
def template_advanced(c, name, email, phone, summary, education, skills, projects, experience, certificates):
    width, height = A4
    margin = 50
    y = height - margin

    def header(title):
        nonlocal y
        c.setFont("Helvetica-Bold", 14)
        c.drawString(margin, y, title)
        y -= 10
        c.line(margin, y, width - margin, y)
        y -= 20

    def bullet_list(text):
        nonlocal y
        c.setFont("Helvetica", 11)
        for line in wrap_text(text, 90):
            if y < 60:
                c.showPage()
                y = height - margin
            c.drawString(margin + 15, y, f"• {line}")
            y -= 14
        y -= 10

    c.setFont("Helvetica-Bold", 20)
    c.drawString(margin, y, name)
    y -= 25

    c.setFont("Helvetica", 11)
    c.drawString(margin, y, f"{email}  |  {phone}")
    y -= 30

    header("PROFILE SUMMARY")
    bullet_list(summary)

    header("SKILLS")
    bullet_list(skills)

    header("PROJECTS")
    bullet_list(projects)

    header("EXPERIENCE")
    bullet_list(experience)

    header("EDUCATION")
    bullet_list(education)

    header("CERTIFICATES")
    bullet_list(certificates)


# GUI SETUPd
root = tk.Tk()
root.title("Resume Builder - PDF Export")

entry_name = tk.Entry(root, width=50)
entry_email = tk.Entry(root, width=50)
entry_phone = tk.Entry(root, width=50)
text_summary = tk.Text(root, height=3, width=50, wrap=tk.WORD)
text_education = tk.Text(root, height=4, width=50, wrap=tk.WORD)
text_skills = tk.Text(root, height=4, width=50, wrap=tk.WORD)
text_projects = tk.Text(root, height=6, width=50, wrap=tk.WORD)
text_experience = tk.Text(root, height=5, width=50, wrap=tk.WORD)
text_certificates = tk.Text(root, height=2, width=50, wrap=tk.WORD)

labels = [
    "Full Name",
    "Email",
    "Phone",
    "Profile Summary",
    "Education",
    "Skills",
    "Projects",
    "Experience",
    "Certificates"
]

entries = [
    entry_name,
    entry_email,
    entry_phone,
    text_summary,
    text_education,
    text_skills,
    text_projects,
    text_experience,
    text_certificates
]

# Place all fields
for i, (label, widget) in enumerate(zip(labels, entries)):
    tk.Label(root, text=label).grid(row=i, column=0, sticky="e")
    widget.grid(row=i, column=1, padx=10, pady=5)

# Fix row indexing
row = len(labels)

tk.Button(root, text="Upload Photo", command=upload_photo).grid(row=row, column=0, pady=10)

row += 1
template_choice = tk.StringVar()
template_choice.set("Advanced")
tk.Label(root, text="Template").grid(row=row, column=0, sticky="e")
tk.OptionMenu(root, template_choice, "Advanced").grid(row=row, column=1, sticky="w")

row += 1
tk.Button(root, text="Generate PDF Resume", command=generate_pdf_resume).grid(row=row, column=1, pady=15)

root.mainloop()