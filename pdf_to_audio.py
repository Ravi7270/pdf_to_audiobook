import pyttsx3
import PyPDF2
from tkinter import *
from tkinter import filedialog, messagebox


root = Tk()
root.title("PDF to Audio Converter")
root.geometry("700x450")
root.resizable(False, False)
root.configure(bg="#F5F7FA")

selected_pdf = StringVar()
selected_pdf.set("No PDF selected")


def select_pdf():
    file_path = filedialog.askopenfilename(
        filetypes=[("PDF Files", "*.pdf")]
    )
    if file_path:
        selected_pdf.set(file_path)
        convert_btn.config(state=NORMAL)

def convert_pdf():
    try:
        pdf_path = selected_pdf.get()
        if pdf_path == "No PDF selected":
            messagebox.showwarning("Warning", "Please select a PDF file")
            return

        engine = pyttsx3.init()
        reader = PyPDF2.PdfReader(open(pdf_path, "rb"))

        text = ""
        for page in reader.pages:
            content = page.extract_text()
            if content:
                text += content + "\n"

        output_file = "pdf_to_audio.MP3"
        engine.save_to_file(text, output_file)
        engine.runAndWait()

        messagebox.showinfo("Success", f"Audio saved as {output_file}")

    except Exception as e:
        messagebox.showerror("Error", str(e))

Label(root,text="PDF to Audio Converter",font=("Helvetica", 26, "bold"),bg="#F5F7FA").pack(pady=25)
Frame_box = Frame(root, bg="white", bd=2, relief=RIDGE)
Frame_box.pack(padx=40, pady=20, fill=X)
Label(Frame_box,text="Selected PDF:",font=("Helvetica", 14),bg="white").pack(anchor=W, padx=10, pady=(10, 0))
Label(Frame_box,textvariable=selected_pdf,font=("Helvetica", 12),bg="white",fg="green", wraplength=580,justify=LEFT).pack(padx=10, pady=5)
Button(root,text="Select PDF File",font=("Helvetica", 16),bg="#2196F3",fg="white",width=20,command=select_pdf).pack(pady=15)
convert_btn = Button(root,text="Convert to Audio",font=("Helvetica", 16),bg="#21F395",fg="white",width=20,state=DISABLED,command=convert_pdf)
convert_btn.pack(pady=10)
Label(root,text="Developed by Ravi",font=("Helvetica", 11),bg="#F5F7FA").pack(side=BOTTOM, pady=15)
root.mainloop()
