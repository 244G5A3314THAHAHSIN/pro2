import tkinter as tk
from tkinter import filedialog, messagebox
import qrcode
from PIL import Image
import cv2
from pyzbar.pyzbar import decode
import numpy as np

# --- Function to generate QR Code ---
def generate_qr():
    data = entry_text.get()
    if not data.strip():
        messagebox.showerror("Error", "Please enter text or URL!")
        return
    
    filename = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG Files", "*.png")])
    if filename:
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill="black", back_color="white")
        img.save(filename)
        messagebox.showinfo("Success", f"QR Code saved as {filename}")

# --- Function to scan QR Code ---
def scan_qr():
    cap = cv2.VideoCapture(0)
    messagebox.showinfo("QR Scanner", "Press 'Q' to stop scanning.")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        for code in decode(frame):
            qr_data = code.data.decode("utf-8")
            print(f"QR Code Data: {qr_data}")
            pts = code.polygon
            pts = [(pt.x, pt.y) for pt in pts]
            cv2.polylines(frame, [np.array(pts, dtype=np.int32)], True, (0, 255, 0), 3)
            cv2.putText(frame, qr_data, (pts[0][0], pts[0][1]-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,0,0), 2)

        cv2.imshow("QR Code Scanner", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

# --- GUI Setup ---
root = tk.Tk()
root.title("QR Code Generator & Scanner")
root.geometry("400x250")
root.resizable(False, False)

label_title = tk.Label(root, text="QR Code Generator & Scanner", font=("Arial", 14, "bold"))
label_title.pack(pady=10)

entry_text = tk.Entry(root, width=40, font=("Arial", 12))
entry_text.pack(pady=5)

btn_generate = tk.Button(root, text="Generate QR Code", command=generate_qr, width=20)
btn_generate.pack(pady=5)

btn_scan = tk.Button(root, text="Scan QR Code", command=scan_qr, width=20)
btn_scan.pack(pady=5)

root.mainloop()
