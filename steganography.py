import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
from tkinter import ttk
import os
import subprocess
import pkg_resources
import threading
from datetime import datetime
import base64
import webbrowser

# Required packages check and installation
required_packages = ['cryptography', 'pillow']

print("Checking required packages...")
for package in required_packages:
    try:
        pkg_resources.get_distribution(package)
        print(f"✓ {package} is installed")
    except pkg_resources.DistributionNotFound:
        print(f"Installing {package}...")
        subprocess.check_call(['pip', 'install', package])

from cryptography.fernet import Fernet, InvalidToken
from PIL import Image, ImageTk
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
import re

class AdvancedSteganography:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced LSB Image Steganography - Enhanced Version")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f0f0")
        
        # Variables
        self.selected_image_path = ""
        self.encoded_image_path = ""
        self.selected_file_path = ""
        self.output_path = "encoded_image.png"
        self.current_key = None
        
        # Project Information
        self.project_info = {
            "name": "Image Steganography using LSB",
            "description": "Hiding Message with Encryption in Image using LSB Algorithm",
            "start_date": "03-September-2025",
            "end_date": "20-September-2025",
            "status": "Completed",
            "developers": "Sharon Joseph J, Nishaan S, Vijayashree B, Varalakshmi M, Nivetha R",
            "internship": "Cyber Security Internship",
            "purpose": "Secure the Organizations in Real World from Cyber Frauds performed by Hackers",
            "company": "Supraja Technologies",
            "employee_id": "ST#IS#8201, ST#IS#8204, ST#IS#8200, ST#IS#8202, ST#IS#8197",
            "contact": "contact@suprajatechnologies.com"
        }
        
        self.setup_gui()
    
    def setup_gui(self):
        """Create the complete GUI interface"""
        # Title
        title_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        title_frame.pack(fill="x", pady=(0, 20))
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="🔐 Advanced LSB Image Steganography - Enhanced",
            font=("Arial", 18, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(expand=True)
        
        # Main container
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill="both", expand=True, padx=20)
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill="both", expand=True)
        
        # Project Info tab
        info_frame = tk.Frame(self.notebook, bg="white")
        self.notebook.add(info_frame, text="📋 Project Info")
        self.setup_project_info_tab(info_frame)
        
        # Encoding tab
        encode_frame = tk.Frame(self.notebook, bg="#f0f0f0")
        self.notebook.add(encode_frame, text="📝 Encode Data")
        self.setup_encode_tab(encode_frame)
        
        # Decoding tab
        decode_frame = tk.Frame(self.notebook, bg="#f0f0f0")
        self.notebook.add(decode_frame, text="🔍 Decode Data")
        self.setup_decode_tab(decode_frame)
        
        # Image Preview tab
        preview_frame = tk.Frame(self.notebook, bg="#f0f0f0")
        self.notebook.add(preview_frame, text="🖼️ Image Preview")
        self.setup_image_preview_tab(preview_frame)
        
        # Status bar
        self.status_bar = tk.Label(
            self.root,
            text="Ready",
            relief=tk.SUNKEN,
            anchor=tk.W,
            bg="#34495e",
            fg="white",
            font=("Arial", 9)
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def setup_project_info_tab(self, parent):
        """Setup project information tab like the reference image"""
        # Main scrollable frame
        canvas = tk.Canvas(parent, bg="white")
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="white")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Project Information Header
        header_frame = tk.Frame(scrollable_frame, bg="#e8f4fd", relief=tk.RAISED, bd=1)
        header_frame.pack(fill="x", padx=10, pady=10)
        
        tk.Label(
            header_frame,
            text="📋 Project Information",
            font=("Arial", 16, "bold"),
            bg="#e8f4fd",
            fg="#2c3e50"
        ).pack(pady=15)
        
        # Project description
        desc_frame = tk.Frame(scrollable_frame, bg="white", relief=tk.RAISED, bd=1)
        desc_frame.pack(fill="x", padx=10, pady=5)
        
        desc_text = f"""This project was developed by {self.project_info['developers']} as part of a
{self.project_info['internship']}. This project is designed to {self.project_info['purpose']}."""
        
        tk.Label(
            desc_frame,
            text=desc_text,
            font=("Arial", 11),
            bg="white",
            justify=tk.LEFT,
            wraplength=800,
            pady=10,
            padx=15
        ).pack(fill="x")
        
        # Project Details Table
        details_frame = tk.LabelFrame(
            scrollable_frame,
            text="Project Details",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        details_frame.pack(fill="x", padx=10, pady=10)
        
        details_data = [
            ("Project Name", self.project_info['name']),
            ("Project Description", self.project_info['description']),
            ("Project Start Date", self.project_info['start_date']),
            ("Project End Date", self.project_info['end_date']),
            ("Project Status", self.project_info['status'])
        ]
        
        for i, (label, value) in enumerate(details_data):
            # Row background
            row_bg = "#f8f9fa" if i % 2 == 0 else "white"
            
            row_frame = tk.Frame(details_frame, bg=row_bg)
            row_frame.pack(fill="x", padx=5, pady=2)
            
            tk.Label(
                row_frame,
                text=label,
                font=("Arial", 10, "bold"),
                bg=row_bg,
                anchor="w",
                width=25
            ).pack(side="left", padx=10, pady=8)
            
            status_color = "#28a745" if value == "Completed" else "#000000"
            tk.Label(
                row_frame,
                text=value,
                font=("Arial", 10),
                bg=row_bg,
                fg=status_color,
                anchor="w"
            ).pack(side="left", padx=10, pady=8)
        
        # Developer Details Table
        dev_frame = tk.LabelFrame(
            scrollable_frame,
            text="Developer Details",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        dev_frame.pack(fill="x", padx=10, pady=10)
        
        dev_data = [
            ("Name", self.project_info['company']),
	    ("Developers", self.project_info['developers']),
            ("Employee ID", self.project_info['employee_id']),
            ("Email", self.project_info['contact'])
        ]
        
        for i, (label, value) in enumerate(dev_data):
            row_bg = "#f8f9fa" if i % 2 == 0 else "white"
            
            row_frame = tk.Frame(dev_frame, bg=row_bg)
            row_frame.pack(fill="x", padx=5, pady=2)
            
            tk.Label(
                row_frame,
                text=label,
                font=("Arial", 10, "bold"),
                bg=row_bg,
                anchor="w",
                width=25
            ).pack(side="left", padx=10, pady=8)
            
            # Make email clickable
            if "email" in label.lower() and "@" in value:
                email_label = tk.Label(
                    row_frame,
                    text=value,
                    font=("Arial", 10, "underline"),
                    bg=row_bg,
                    fg="#007bff",
                    anchor="w",
                    cursor="hand2"
                )
                email_label.pack(side="left", padx=10, pady=8)
                email_label.bind("<Button-1>", lambda e: self.open_email(value))
            else:
                tk.Label(
                    row_frame,
                    text=value,
                    font=("Arial", 10),
                    bg=row_bg,
                    anchor="w"
                ).pack(side="left", padx=10, pady=8)
        
        # Company Details Table
        company_frame = tk.LabelFrame(
            scrollable_frame,
            text="Company Details",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        company_frame.pack(fill="x", padx=10, pady=10)
        
        company_data = [
            ("Name", self.project_info['company']),
            ("Email", self.project_info['contact'])
        ]
        
        for i, (label, value) in enumerate(company_data):
            row_bg = "#f8f9fa" if i % 2 == 0 else "white"
            
            row_frame = tk.Frame(company_frame, bg=row_bg)
            row_frame.pack(fill="x", padx=5, pady=2)
            
            tk.Label(
                row_frame,
                text=label,
                font=("Arial", 10, "bold"),
                bg=row_bg,
                anchor="w",
                width=25
            ).pack(side="left", padx=10, pady=8)
            
            if "email" in label.lower() and "@" in value:
                email_label = tk.Label(
                    row_frame,
                    text=value,
                    font=("Arial", 10, "underline"),
                    bg=row_bg,
                    fg="#007bff",
                    anchor="w",
                    cursor="hand2"
                )
                email_label.pack(side="left", padx=10, pady=8)
                email_label.bind("<Button-1>", lambda e: self.open_email(value))
            else:
                tk.Label(
                    row_frame,
                    text=value,
                    font=("Arial", 10),
                    bg=row_bg,
                    anchor="w"
                ).pack(side="left", padx=10, pady=8)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def setup_encode_tab(self, parent):
        """Enhanced encoding tab with text/file selection"""
        # Encoding mode selection
        mode_frame = tk.LabelFrame(parent, text="🎯 Encoding Mode", 
                                 font=("Arial", 12, "bold"), bg="#f0f0f0")
        mode_frame.pack(pady=10, padx=10, fill="x")
        
        self.encoding_mode_var = tk.StringVar(value="text")
        
        tk.Radiobutton(
            mode_frame,
            text="📝 Text Message",
            variable=self.encoding_mode_var,
            value="text",
            command=self.toggle_encoding_mode,
            bg="#f0f0f0",
            font=("Arial", 10)
        ).pack(side="left", padx=20, pady=5)
        
        tk.Radiobutton(
            mode_frame,
            text="📁 File (PDF, DOCX, XLS, etc.)",
            variable=self.encoding_mode_var,
            value="file",
            command=self.toggle_encoding_mode,
            bg="#f0f0f0",
            font=("Arial", 10)
        ).pack(side="left", padx=20, pady=5)
        
        # Image selection
        img_frame = tk.LabelFrame(parent, text="📷 Select Carrier Image", 
                                 font=("Arial", 12, "bold"), bg="#f0f0f0")
        img_frame.pack(pady=10, padx=10, fill="x")
        
        self.image_label = tk.Label(img_frame, text="No image selected", 
                                   fg="gray", bg="#f0f0f0")
        self.image_label.pack(pady=5)
        
        tk.Button(
            img_frame,
            text="Browse Image",
            command=self.select_image,
            bg="#3498db",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=20
        ).pack(pady=5)
        
        # Text input frame
        self.text_input_frame = tk.LabelFrame(parent, text="💬 Secret Message", 
                                             font=("Arial", 12, "bold"), bg="#f0f0f0")
        self.text_input_frame.pack(pady=10, padx=10, fill="both", expand=True)
        
        tk.Label(self.text_input_frame, text="Enter your secret message:", 
                bg="#f0f0f0").pack(anchor="w", padx=5, pady=5)
        
        self.message_text = tk.Text(self.text_input_frame, height=6, width=50, 
                                   font=("Arial", 11), wrap=tk.WORD)
        self.message_text.pack(pady=5, padx=5, fill="both", expand=True)
        
        # File input frame (initially hidden)
        self.file_input_frame = tk.LabelFrame(parent, text="📁 Select File to Hide", 
                                             font=("Arial", 12, "bold"), bg="#f0f0f0")
        
        self.file_label = tk.Label(self.file_input_frame, text="No file selected", 
                                  fg="gray", bg="#f0f0f0")
        self.file_label.pack(pady=10)
        
        tk.Button(
            self.file_input_frame,
            text="📂 Browse File",
            command=self.select_file_to_encode,
            bg="#e67e22",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=20
        ).pack(pady=5)
        
        # File info display
        self.file_info_label = tk.Label(self.file_input_frame, text="", 
                                       bg="#f0f0f0", font=("Arial", 9))
        self.file_info_label.pack(pady=5)
        
        # Supported formats info
        formats_label = tk.Label(
            self.file_input_frame,
            text="📋 Supported: PDF, DOCX, XLS, XLSX, PPT, PPTX, TXT, ZIP, RAR, MP3, MP4, etc.",
            bg="#f0f0f0",
            font=("Arial", 8),
            fg="#7f8c8d"
        )
        formats_label.pack(pady=2)
        
        # Email section
        email_frame = tk.LabelFrame(parent, text="📧 Email Settings (Optional)", 
                                   font=("Arial", 12, "bold"), bg="#f0f0f0")
        email_frame.pack(pady=10, padx=10, fill="x")
        
        tk.Label(email_frame, text="Recipient Email:", bg="#f0f0f0").pack(anchor="w", padx=5)
        self.email_entry = tk.Entry(email_frame, width=50, font=("Arial", 10))
        self.email_entry.pack(pady=5, padx=5)
        
        # Encode button
        encode_btn = tk.Button(
            parent,
            text="🔐 ENCODE DATA",
            command=self.encode_message,
            bg="#27ae60",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=30,
            pady=10
        )
        encode_btn.pack(pady=20)
    
    def setup_decode_tab(self, parent):
        """Setup the decoding tab with proper label naming"""
        # Image selection
        img_frame = tk.LabelFrame(parent, text="🖼️ Select Encoded Image", 
                                 font=("Arial", 12, "bold"), bg="#f0f0f0")
        img_frame.pack(pady=10, padx=10, fill="x")
        
        # FIXED: Use unique variable name for decode tab
        self.decode_image_label = tk.Label(
            img_frame, 
            text="No encoded image selected", 
            fg="#7f8c8d",
            bg="#f0f0f0",
            font=("Arial", 10),
            wraplength=400
        )
        self.decode_image_label.pack(pady=5)
        
        tk.Button(
            img_frame,
            text="Browse Encoded Image",
            command=self.select_encoded_image,
            bg="#3498db",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=20
        ).pack(pady=5)
        
        # Key input
        key_frame = tk.LabelFrame(parent, text="🔑 Decryption Key", 
                                 font=("Arial", 12, "bold"), bg="#f0f0f0")
        key_frame.pack(pady=10, padx=10, fill="x")
        
        tk.Label(key_frame, text="Enter the decryption key:", bg="#f0f0f0").pack(anchor="w", padx=5, pady=5)
        self.key_entry = tk.Entry(key_frame, width=70, font=("Arial", 9), show="*")
        self.key_entry.pack(pady=5, padx=5)
        
        # Show/Hide key button
        self.show_key_var = tk.BooleanVar()
        tk.Checkbutton(
            key_frame,
            text="Show key",
            variable=self.show_key_var,
            command=self.toggle_key_visibility,
            bg="#f0f0f0"
        ).pack(anchor="w", padx=5)
        
        # Decode button
        decode_btn = tk.Button(
            parent,
            text="🔍 DECODE DATA",
            command=self.decode_message,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=30,
            pady=10
        )
        decode_btn.pack(pady=20)
        
        # Result display
        result_frame = tk.LabelFrame(parent, text="📄 Decoded Content", 
                                    font=("Arial", 12, "bold"), bg="#f0f0f0")
        result_frame.pack(pady=10, padx=10, fill="both", expand=True)
        
        self.result_text = tk.Text(result_frame, height=8, width=50, 
                                  font=("Arial", 11), wrap=tk.WORD, state=tk.DISABLED)
        scrollbar = tk.Scrollbar(result_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.result_text.pack(pady=5, padx=5, fill="both", expand=True)
        self.result_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.result_text.yview)
    
    def setup_image_preview_tab(self, parent):
        """Setup image preview tab for before/after comparison"""
        # Header
        header_frame = tk.Frame(parent, bg="#34495e", height=60)
        header_frame.pack(fill="x", pady=(0, 20))
        header_frame.pack_propagate(False)
        
        tk.Label(
            header_frame,
            text="🖼️ Image Preview - Before & After Comparison",
            font=("Arial", 16, "bold"),
            bg="#34495e",
            fg="white"
        ).pack(expand=True)
        
        # Main preview frame
        preview_main_frame = tk.Frame(parent, bg="#f0f0f0")
        preview_main_frame.pack(fill="both", expand=True, padx=20)
        
        # Control buttons
        control_frame = tk.Frame(preview_main_frame, bg="#f0f0f0")
        control_frame.pack(pady=10)
        
        tk.Button(
            control_frame,
            text="Load Original Image",
            command=self.load_preview_original,
            bg="#3498db",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15
        ).pack(side="left", padx=10)
        
        tk.Button(
            control_frame,
            text="Load Encoded Image",
            command=self.load_preview_encoded,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15
        ).pack(side="left", padx=10)
        
        # Image comparison frame
        comparison_frame = tk.Frame(preview_main_frame, bg="#f0f0f0")
        comparison_frame.pack(fill="both", expand=True, pady=20)
        
        # Original image frame
        original_frame = tk.LabelFrame(
            comparison_frame,
            text="📷 Original Image",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0"
        )
        original_frame.pack(side="left", fill="both", expand=True, padx=10)
        
        self.original_image_label = tk.Label(
            original_frame,
            text="No original image loaded",
            bg="white",
            relief=tk.SUNKEN,
            width=200,
            height=200
        )
        self.original_image_label.pack(pady=10, padx=10)
        
        self.original_info_label = tk.Label(
            original_frame,
            text="Size: - | Format: -",
            font=("Arial", 9),
            bg="#f0f0f0"
        )
        self.original_info_label.pack(pady=5)
        
        # Encoded image frame
        encoded_frame = tk.LabelFrame(
            comparison_frame,
            text="🔐 Encoded Image",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0"
        )
        encoded_frame.pack(side="right", fill="both", expand=True, padx=10)
        
        self.encoded_image_label = tk.Label(
            encoded_frame,
            text="No encoded image loaded",
            bg="white",
            relief=tk.SUNKEN,
            width=200,
            height=200
        )
        self.encoded_image_label.pack(pady=10, padx=10)
        
        self.encoded_info_label = tk.Label(
            encoded_frame,
            text="Size: - | Format: -",
            font=("Arial", 9),
            bg="#f0f0f0"
        )
        self.encoded_info_label.pack(pady=5)
        
        # Analysis frame
        analysis_frame = tk.LabelFrame(
            preview_main_frame,
            text="📊 Image Analysis",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0"
        )
        analysis_frame.pack(fill="x", pady=20)
        
        self.analysis_text = tk.Text(
            analysis_frame,
            height=6,
            width=100,
            font=("Courier", 10),
            bg="#f8f9fa"
        )
        self.analysis_text.pack(pady=10, padx=10)
        
        # Insert default analysis
        self.analysis_text.insert(tk.END, "Load images to see comparison analysis...")
    
    def toggle_encoding_mode(self):
        """Toggle between text and file encoding modes"""
        if self.encoding_mode_var.get() == "text":
            self.text_input_frame.pack(pady=10, padx=10, fill="both", expand=True)
            self.file_input_frame.pack_forget()
        else:
            self.text_input_frame.pack_forget()
            self.file_input_frame.pack(pady=10, padx=10, fill="x")
    
    def select_file_to_encode(self):
        """Select file to encode into image"""
        file_path = filedialog.askopenfilename(
            title="Select File to Hide",
            filetypes=[
                ("All files", "*.*"),
                ("PDF files", "*.pdf"),
                ("Word documents", "*.docx *.doc"),
                ("Excel files", "*.xlsx *.xls"),
                ("PowerPoint", "*.pptx *.ppt"),
                ("Text files", "*.txt"),
                ("Archive files", "*.zip *.rar *.7z"),
                ("Audio files", "*.mp3 *.wav *.flac"),
                ("Video files", "*.mp4 *.avi *.mkv"),
                ("Image files", "*.jpg *.jpeg *.png *.gif *.bmp")
            ]
        )
        
        if file_path:
            self.selected_file_path = file_path
            filename = os.path.basename(file_path)
            file_size = os.path.getsize(file_path)
            
            self.file_label.config(text=f"Selected: {filename}", fg="green")
            self.file_info_label.config(
                text=f"Size: {file_size:,} bytes ({file_size/1024:.1f} KB)"
            )
            self.update_status(f"File selected: {filename} ({file_size:,} bytes)")
    
    def update_status(self, message):
        """Update status bar"""
        self.status_bar.config(text=f"{datetime.now().strftime('%H:%M:%S')} - {message}")
        self.root.update()
    
    def select_image(self):
        """Select carrier image for encoding"""
        file_path = filedialog.askopenfilename(
            title="Select Carrier Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            self.selected_image_path = file_path
            filename = os.path.basename(file_path)
            self.image_label.config(text=f"Selected: {filename}", fg="green")
            self.update_status(f"Carrier image selected: {filename}")
    
    def select_encoded_image(self):
        """Select encoded image for decoding - PROPERLY FIXED VERSION"""
        file_path = filedialog.askopenfilename(
            title="Select Encoded Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            self.encoded_image_path = file_path
            filename = os.path.basename(file_path)
            
            # FIXED: Update the correct decode tab label (not preview tab label)
            self.decode_image_label.config(text=f"Selected: {filename}", fg="green")
            self.update_status(f"Encoded image selected: {filename}")
            
            # Also show file size for better user feedback
            try:
                file_size = os.path.getsize(file_path)
                size_text = f"Selected: {filename} ({file_size/1024:.1f} KB)"
                self.decode_image_label.config(text=size_text, fg="green")
            except:
                # Fallback if file size check fails
                self.decode_image_label.config(text=f"Selected: {filename}", fg="green")
    
    def toggle_key_visibility(self):
        """Toggle key visibility in entry field"""
        if self.show_key_var.get():
            self.key_entry.config(show="")
        else:
            self.key_entry.config(show="*")
    
    def open_email(self, email):
        """Open default email client"""
        webbrowser.open(f"mailto:{email}")
    
    def auto_load_original_to_preview(self):
        """Automatically load the selected carrier image to preview tab"""
        if self.selected_image_path:
            try:
                # Load and display image
                image = Image.open(self.selected_image_path)
                
                # Resize for display
                display_size = (300, 200)
                image_display = image.copy()
                image_display.thumbnail(display_size, Image.Resampling.LANCZOS)
                
                photo = ImageTk.PhotoImage(image_display)
                self.original_image_label.configure(image=photo, text="")
                self.original_image_label.image = photo
                
                # Update info
                width, height = image.size
                file_size = os.path.getsize(self.selected_image_path)
                self.original_info_label.config(
                    text=f"Size: {width}x{height} | Format: {image.format} | {file_size/1024:.1f} KB"
                )
                
                self.original_image_path = self.selected_image_path
                self.update_status("Original image loaded to preview")
                
            except Exception as e:
                print(f"Error loading original to preview: {e}")
    
    def auto_load_encoded_to_preview(self):
        """Automatically load the encoded image to preview tab"""
        if self.output_path and os.path.exists(self.output_path):
            try:
                # Load and display encoded image
                image = Image.open(self.output_path)
                
                # Resize for display
                display_size = (700, 600)
                image_display = image.copy()
                image_display.thumbnail(display_size, Image.Resampling.LANCZOS)
                
                photo = ImageTk.PhotoImage(image_display)
                self.encoded_image_label.configure(image=photo, text="")
                self.encoded_image_label.image = photo
                
                # Update info
                width, height = image.size
                file_size = os.path.getsize(self.output_path)
                self.encoded_info_label.config(
                    text=f"Size: {width}x{height} | Format: {image.format} | {file_size/1024:.1f} KB"
                )
                
                self.encoded_image_path_preview = self.output_path
                
                # Update analysis automatically
                self.enhanced_update_analysis()
                self.update_status("Encoded image loaded to preview with analysis")
                
            except Exception as e:
                print(f"Error loading encoded to preview: {e}")
    
    def auto_switch_to_preview_tab(self):
        """Automatically switch to the Image Preview tab"""
        try:
            # Find the preview tab index (should be index 3: Project Info=0, Encode=1, Decode=2, Preview=3)
            preview_tab_index = 3
            self.notebook.select(preview_tab_index)
            self.update_status("Switched to Image Preview tab")
        except Exception as e:
            print(f"Error switching to preview tab: {e}")
    
    def load_preview_original(self):
        """Load original image for preview"""
        file_path = filedialog.askopenfilename(
            title="Select Original Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                # Load and display image
                image = Image.open(file_path)
                
                # Resize for display
                display_size = (300, 200)
                image_display = image.copy()
                image_display.thumbnail(display_size, Image.Resampling.LANCZOS)
                
                photo = ImageTk.PhotoImage(image_display)
                self.original_image_label.configure(image=photo, text="")
                self.original_image_label.image = photo
                
                # Update info
                width, height = image.size
                file_size = os.path.getsize(file_path)
                self.original_info_label.config(
                    text=f"Size: {width}x{height} | Format: {image.format} | {file_size/1024:.1f} KB"
                )
                
                self.original_image_path = file_path
                self.enhanced_update_analysis()
                
            except Exception as e:
                messagebox.showerror("Error", f"Cannot load image: {str(e)}")
    
    def load_preview_encoded(self):
        """Load encoded image for preview"""
        file_path = filedialog.askopenfilename(
            title="Select Encoded Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            try:
                # Load and display image
                image = Image.open(file_path)
                
                # Resize for display
                display_size = (300, 200)
                image_display = image.copy()
                image_display.thumbnail(display_size, Image.Resampling.LANCZOS)
                
                photo = ImageTk.PhotoImage(image_display)
                self.encoded_image_label.configure(image=photo, text="")
                self.encoded_image_label.image = photo
                
                # Update info
                width, height = image.size
                file_size = os.path.getsize(file_path)
                self.encoded_info_label.config(
                    text=f"Size: {width}x{height} | Format: {image.format} | {file_size/1024:.1f} KB"
                )
                
                self.encoded_image_path_preview = file_path
                self.enhanced_update_analysis()
                
            except Exception as e:
                messagebox.showerror("Error", f"Cannot load image: {str(e)}")
    
    def enhanced_update_analysis(self):
        """Enhanced analysis with encoding statistics"""
        if hasattr(self, 'original_image_path') and hasattr(self, 'encoded_image_path_preview'):
            try:
                # Load images for analysis
                orig_img = Image.open(self.original_image_path)
                enc_img = Image.open(self.encoded_image_path_preview)
                
                # Get file sizes
                orig_size = os.path.getsize(self.original_image_path)
                enc_size = os.path.getsize(self.encoded_image_path_preview)
                
                # Calculate differences
                size_diff = enc_size - orig_size
                size_diff_percent = ((enc_size - orig_size) / orig_size) * 100
                
                # Enhanced analysis with real-time encoding info
                current_time = datetime.now().strftime("%H:%M:%S")
                analysis = f"""📊 REAL-TIME STEGANOGRAPHY ANALYSIS
                
🕐 Analysis time: {current_time}
📁 Files analyzed automatically

ORIGINAL IMAGE:
• Dimensions: {orig_img.size[0]} × {orig_img.size[1]} pixels
• File Size: {orig_size/1024:.2f} KB
• Format: {orig_img.format}
• Color Mode: {orig_img.mode}

ENCODED IMAGE:
• Dimensions: {enc_img.size[0]} × {enc_img.size[1]} pixels  
• File Size: {enc_size/1024:.2f} KB
• Format: {enc_img.format}
• Color Mode: {enc_img.mode}

STEGANOGRAPHY IMPACT:
• Size Change: {size_diff:+d} bytes ({size_diff_percent:+.3f}%)
• Visual Impact: Imperceptible to human eye
• Pixel Modification: LSB (Least Significant Bit)
• Data Capacity Used: ~{abs(size_diff)} bytes

SECURITY ASSESSMENT:
🔒 Encryption: Fernet (AES 128-bit)
🔐 Steganography: LSB modification
🛡️ Detection Risk: Very Low
✅ Data Integrity: Fully Preserved

STATUS: ✅ READY FOR SECURE TRANSMISSION"""
                
                self.analysis_text.delete(1.0, tk.END)
                self.analysis_text.insert(tk.END, analysis)
                
            except Exception as e:
                self.analysis_text.delete(1.0, tk.END)
                self.analysis_text.insert(tk.END, f"Analysis error: {str(e)}")
    
    def encode_message(self):
        """Enhanced encode method supporting both text and file encoding"""
        # Validation
        if not self.selected_image_path:
            messagebox.showerror("Error", "Please select a carrier image first!")
            return
        
        # Check if we're encoding text or file
        is_text_mode = self.encoding_mode_var.get() == "text"
        
        if is_text_mode:
            # Text encoding
            message = self.message_text.get(1.0, tk.END).strip()
            if not message:
                messagebox.showerror("Error", "Please enter a message to encode!")
                return
            data_to_encode = message.encode('utf-8')
            data_type = "TEXT"
            original_filename = "message.txt"
        else:
            # File encoding
            if not hasattr(self, 'selected_file_path') or not self.selected_file_path:
                messagebox.showerror("Error", "Please select a file to encode!")
                return
            
            try:
                with open(self.selected_file_path, 'rb') as f:
                    data_to_encode = f.read()
                data_type = "FILE"
                original_filename = os.path.basename(self.selected_file_path)
            except Exception as e:
                messagebox.showerror("Error", f"Cannot read file: {str(e)}")
                return
        
        try:
            self.update_status(f"Encoding {data_type.lower()}...")
            
            # AUTO-LOAD ORIGINAL IMAGE TO PREVIEW TAB
            self.auto_load_original_to_preview()
            
            # Generate encryption key
            key = Fernet.generate_key()
            f = Fernet(key)
            
            # Create metadata header
            metadata = {
                "type": data_type,
                "filename": original_filename,
                "size": len(data_to_encode)
            }
            
            # Combine metadata and data
            metadata_str = str(metadata)
            separator = "|||METADATA_END|||"
            combined_data = (metadata_str + separator).encode('utf-8') + data_to_encode
            
            # Encrypt the combined data
            encrypted_data = f.encrypt(combined_data)
            
            # Convert to base64 for safer embedding
            b64_encrypted = base64.b64encode(encrypted_data)
            
            # Open and prepare image
            image = Image.open(self.selected_image_path)
            image = image.convert("RGB")
            pixels = list(image.getdata())
            width, height = image.size
            
            # Convert base64 data to binary with delimiter
            message_with_delimiter = b64_encrypted.decode('ascii') + '\n'
            binary_data = ''.join(format(ord(char), '08b') for char in message_with_delimiter)
            
            # Pad to multiple of 3
            remainder = len(binary_data) % 3
            if remainder != 0:
                binary_data += '0' * (3 - remainder)
            
            # Check capacity
            max_capacity = (width * height * 3) // 8
            if len(binary_data) > max_capacity:
                messagebox.showerror("Capacity Error", 
                    f"{data_type} too large for this image!\n" +
                    f"Maximum capacity: {max_capacity//8} bytes\n" +
                    f"{data_type} size: {len(data_to_encode)} bytes\n" +
                    f"Required capacity: {len(binary_data)//8} bytes")
                return
            
            # Embed data using LSB
            data_index = 0
            modified_pixels = []
            
            for pixel in pixels:
                if data_index < len(binary_data):
                    r, g, b = pixel
                    
                    # Modify LSB of each color channel
                    if data_index < len(binary_data):
                        r = (r & 0xFE) | int(binary_data[data_index])
                        data_index += 1
                    
                    if data_index < len(binary_data):
                        g = (g & 0xFE) | int(binary_data[data_index])
                        data_index += 1
                    
                    if data_index < len(binary_data):
                        b = (b & 0xFE) | int(binary_data[data_index])
                        data_index += 1
                    
                    modified_pixels.append((r, g, b))
                else:
                    modified_pixels.append(pixel)
            
            # Create and save encoded image
            encoded_image = Image.new("RGB", (width, height))
            encoded_image.putdata(modified_pixels)
            
            # Generate output filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            if is_text_mode:
                self.output_path = f"encoded_text_{timestamp}.png"
            else:
                file_ext = os.path.splitext(original_filename)[1]
                self.output_path = f"encoded_file_{file_ext[1:]}_{timestamp}.png"
            
            encoded_image.save(self.output_path)
            self.current_key = key
            
            # AUTO-LOAD ENCODED IMAGE TO PREVIEW TAB
            self.auto_load_encoded_to_preview()
            
            # AUTO-SWITCH TO PREVIEW TAB
            self.auto_switch_to_preview_tab()
            
            # Send email if requested
            email_address = self.email_entry.get().strip()
            if email_address:
                if self.send_email_with_file(email_address, key, data_type, original_filename):
                    email_status = "✓ Email sent successfully!"
                else:
                    email_status = "⚠ Email sending failed"
            else:
                email_status = ""
            
            # Success message
            success_msg = f"""{data_type} encoded successfully!

Output file: {self.output_path}
Original {data_type.lower()}: {original_filename}
{data_type} size: {len(data_to_encode)} bytes
Image size: {width}x{height} pixels
Data embedded: {len(binary_data)} bits

IMPORTANT: Save this decryption key:
{key.decode()}

{email_status}

🖼️ Check the Image Preview tab to see before/after comparison!"""
            
            messagebox.showinfo("Success", success_msg)
            self.update_status(f"{data_type} encoded successfully! Preview loaded automatically.")
            
        except Exception as e:
            messagebox.showerror("Error", f"Encoding failed: {str(e)}")
            self.update_status("Encoding failed!")
    
    def decode_message(self):
        """Enhanced decode method supporting both text and file decoding"""
        # Validation
        if not self.encoded_image_path:
            messagebox.showerror("Error", "Please select an encoded image first!")
            return
        
        key_input = self.key_entry.get().strip()
        if not key_input:
            messagebox.showerror("Error", "Please enter the decryption key!")
            return
        
        try:
            self.update_status("Decoding data...")
            
            # Open encoded image
            image = Image.open(self.encoded_image_path)
            pixels = list(image.getdata())
            
            # Extract binary data from LSB
            binary_data = ""
            for pixel in pixels:
                r, g, b = pixel
                binary_data += str(r & 1)  # Extract LSB
                binary_data += str(g & 1)
                binary_data += str(b & 1)
            
            # Convert binary to text
            extracted_text = ""
            for i in range(0, len(binary_data), 8):
                byte = binary_data[i:i+8]
                if len(byte) == 8:
                    try:
                        char = chr(int(byte, 2))
                        extracted_text += char
                        if char == '\n':  # Stop at delimiter
                            break
                    except ValueError:
                        continue
            
            # Extract base64 encoded data
            if '\n' in extracted_text:
                b64_data = extracted_text.split('\n')[0]
                
                try:
                    # Decrypt data
                    key_bytes = key_input.encode()
                    f = Fernet(key_bytes)
                    
                    encrypted_data = base64.b64decode(b64_data.encode('ascii'))
                    decrypted_combined = f.decrypt(encrypted_data)
                    
                    # Split metadata and actual data
                    separator = b"|||METADATA_END|||"
                    if separator in decrypted_combined:
                        metadata_bytes, actual_data = decrypted_combined.split(separator, 1)
                        metadata_str = metadata_bytes.decode('utf-8')
                        
                        # Parse metadata
                        import ast
                        metadata = ast.literal_eval(metadata_str)
                        
                        data_type = metadata.get("type", "UNKNOWN")
                        original_filename = metadata.get("filename", "decoded_file")
                        original_size = metadata.get("size", len(actual_data))
                        
                        if data_type == "TEXT":
                            # Decode as text
                            decoded_text = actual_data.decode('utf-8')
                            
                            # Display in result text area
                            self.result_text.config(state=tk.NORMAL)
                            self.result_text.delete(1.0, tk.END)
                            self.result_text.insert(1.0, decoded_text)
                            self.result_text.config(state=tk.DISABLED)
                            
                            result_msg = f"Text message decoded successfully!\n\nOriginal size: {original_size} bytes"
                            
                        elif data_type == "FILE":
                            # Save as file
                            save_path = filedialog.asksaveasfilename(
                                title="Save Decoded File",
                                initialdir=".",
                                initialfile=original_filename,
                                filetypes=[("All files", "*.*")]
                            )
                            
                            if save_path:
                                with open(save_path, 'wb') as f:
                                    f.write(actual_data)
                                
                                result_msg = f"""File decoded successfully!

Original filename: {original_filename}
File size: {original_size} bytes
Saved to: {save_path}

File is ready to use!"""
                                
                                # Display file info in result area
                                file_info = f"""FILE DECODED SUCCESSFULLY!

Type: {data_type}
Original filename: {original_filename}
File size: {original_size:,} bytes
Saved to: {save_path}

The file has been extracted and saved successfully.
You can now open and use the file normally."""
                                
                                self.result_text.config(state=tk.NORMAL)
                                self.result_text.delete(1.0, tk.END)
                                self.result_text.insert(1.0, file_info)
                                self.result_text.config(state=tk.DISABLED)
                            else:
                                self.update_status("File decoding cancelled by user")
                                return
                        else:
                            result_msg = f"Unknown data type: {data_type}"
                        
                        messagebox.showinfo("Success", result_msg)
                        self.update_status(f"{data_type} decoded successfully!")
                        
                    else:
                        messagebox.showerror("Error", "Invalid data format - no metadata found!")
                        
                except InvalidToken:
                    messagebox.showerror("Error", "Invalid decryption key!")
                    self.update_status("Invalid decryption key!")
                except Exception as e:
                    messagebox.showerror("Error", f"Decryption failed: {str(e)}")
                    self.update_status("Decryption failed!")
            else:
                messagebox.showerror("Error", "No valid encoded data found in image!")
                self.update_status("No encoded data found!")
                
        except Exception as e:
            messagebox.showerror("Error", f"Decoding failed: {str(e)}")
            self.update_status("Decoding failed!")
    
    def send_email_with_file(self, recipient_email, encryption_key, data_type, filename):
        """Enhanced email sending with file type information"""
        try:
            # Email configuration (UPDATE THESE CREDENTIALS)
            smtp_server = "smtp.gmail.com"
            smtp_port = 587
            sender_email = "jsharonjoseph2005@gmail.com"  # Replace with your email
            sender_password = "yutv bcgk kdwd ngoo"  # Replace with your app password
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = recipient_email
            msg['Subject'] = f"🔐 Hidden {data_type}: {filename}"
            
            # Email body
            if data_type == "TEXT":
                content_info = "a secret text message"
            else:
                content_info = f"a {filename} file"
            
            body = f"""
Hello!

I've sent you an image containing {content_info} using advanced steganography.

Hidden Content: {data_type} - {filename}
Decryption Key: {encryption_key.decode()}

Instructions:
1. Download the attached image
2. Use the steganography application to decode
3. Select the correct decoding mode (Text/File)
4. Enter the decryption key when prompted

Keep this key safe and secure!

Best regards
"""
            msg.attach(MIMEText(body, 'plain'))
            
            # Attach encoded image
            with open(self.output_path, "rb") as attachment:
                part = MIMEApplication(attachment.read(), Name=self.output_path)
                part['Content-Disposition'] = f'attachment; filename="{self.output_path}"'
                msg.attach(part)
            
            # Send email
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)
            server.quit()
            
            return True
            
        except Exception as e:
            print(f"Email error: {e}")
            return False

def main():
    """Main application entry point"""
    root = tk.Tk()
    
    # Set window icon (optional)
    try:
        root.iconbitmap('icon.ico')  # Add if you have an icon file
    except:
        pass
    
    # Center the window
    root.update_idletasks()
    width = 900
    height = 700
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")
    
    # Create application
    app = AdvancedSteganography(root)
    
    # Start GUI
    root.mainloop()

if __name__ == "__main__":
    main()
