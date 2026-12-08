import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk
from datetime import datetime

import auth as A


USERS_FILE = Path(__file__).with_name("users detail.txt")
EMAILS_FILE = Path(__file__).with_name("email logs.txt")

COLORS = {
    "background": "#F7F2EA",
    "surface": "#FFFCF8",
    "surface_alt": "#F0E7DF",
    "burgundy": "#5B1832",
    "burgundy_dark": "#3D1023",
    "burgundy_light": "#7D304A",
    "text": "#30252A",
    "muted": "#786B70",
    "border": "#E2D6D0",
    "white": "#FFFFFF",
    "success": "#42634D",
    "danger": "#9B3945",
}


def read_rows(path):
    try:
        with path.open("r", encoding="utf-8") as file:
            return [line.rstrip("\r\n") for line in file if line.strip()]
    except FileNotFoundError:
        return []


def read_emails():
    emails = []
    for row in read_rows(EMAILS_FILE):
        fields = row.split(",", 6)
        if len(fields) == 7:
            email_id, status, sender, recipient, subject, body, timestamp = fields
            emails.append(
                {
                    "id": email_id,
                    "status": status,
                    "sender": sender,
                    "recipient": recipient,
                    "subject": subject,
                    "body": body,
                    "timestamp": timestamp,
                    "row": row,
                }
            )
    return emails


class EmailClient:
    def __init__(self, root):
        self.root = root
        self.root.title("Offline Mail")
        self.root.geometry("1040x700")
        self.root.minsize(860, 600)
        self.root.configure(bg=COLORS["background"])
        self.user_email = None
        self.page = "home"
        self.visible_emails = []
        self.search_var = tk.StringVar()

        style = ttk.Style(root)
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background=COLORS["surface"],
            fieldbackground=COLORS["surface"],
            foreground=COLORS["text"],
            rowheight=34,
            borderwidth=0,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Treeview.Heading",
            background=COLORS["surface_alt"],
            foreground=COLORS["burgundy"],
            font=("Segoe UI", 9, "bold"),
            padding=(8, 9),
            relief="flat",
        )
        style.map(
            "Treeview",
            background=[("selected", COLORS["burgundy"])],
            foreground=[("selected", COLORS["white"])],
        )
        style.configure(
            "Vertical.TScrollbar",
            background=COLORS["surface_alt"],
            troughcolor=COLORS["background"],
            bordercolor=COLORS["background"],
            arrowcolor=COLORS["burgundy"],
        )
        self.show_home()

    def clear(self):
        for child in self.root.winfo_children():
            child.destroy()

    def button(self, parent, text, command, style="primary", **kwargs):
        styles = {
            "primary": (COLORS["burgundy"], COLORS["white"], COLORS["burgundy_light"]),
            "secondary": (COLORS["surface_alt"], COLORS["burgundy"], "#E6D8D1"),
            "danger": (COLORS["danger"], COLORS["white"], "#7D2935"),
            "sidebar": (COLORS["burgundy"], "#EDE0E3", COLORS["burgundy_light"]),
        }
        background, foreground, active = styles[style]
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=background,
            fg=foreground,
            activebackground=active,
            activeforeground=foreground,
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=9,
            **kwargs,
        )

    def label(self, parent, text, **kwargs):
        return tk.Label(
            parent,
            text=text,
            bg=kwargs.pop("bg", COLORS["background"]),
            fg=kwargs.pop("fg", COLORS["text"]),
            font=kwargs.pop("font", ("Segoe UI", 10)),
            **kwargs,
        )

    def show_home(self):
        self.user_email = None
        self.page = "home"
        self.clear()
        frame = tk.Frame(self.root, bg=COLORS["background"])
        frame.pack(fill="both", expand=True)

        card = tk.Frame(frame, bg=COLORS["surface"], padx=62, pady=48)
        card.place(relx=0.5, rely=0.5, anchor="center")
        self.label(
            card,
            "OFFLINE MAIL",
            bg=COLORS["surface"],
            fg=COLORS["burgundy"],
            font=("Segoe UI", 12, "bold"),
        ).pack()
        self.label(
            card,
            "Your inbox, on your terms.",
            bg=COLORS["surface"],
            font=("Segoe UI", 25, "bold"),
            pady=14,
        ).pack()
        self.label(
            card,
            "A simple, private email client that works locally.",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Segoe UI", 11),
        ).pack(pady=(0, 25))
        self.button(card, "Log in", self.show_login, width=28).pack(pady=5)
        self.button(card, "Create an account", self.open_registration, "secondary", width=28).pack(pady=5)
        self.button(card, "Exit", self.root.destroy, "secondary", width=28).pack(pady=(5, 0))

    def show_login(self):
        self.page = "login"
        self.clear()
        frame = tk.Frame(self.root, bg=COLORS["background"], padx=40, pady=35)
        frame.pack(fill="both", expand=True)
        self.button(frame, "← Back", self.show_home, "secondary").pack(anchor="nw")
        card = tk.Frame(frame, bg=COLORS["surface"], padx=48, pady=38)
        card.place(relx=0.5, rely=0.52, anchor="center")

        self.label(card, "Welcome back", bg=COLORS["surface"], fg=COLORS["burgundy"],
                   font=("Segoe UI", 23, "bold")).pack(anchor="w")
        self.label(card, "Log in to your offline mailbox.", bg=COLORS["surface"],
                   fg=COLORS["muted"]).pack(anchor="w", pady=(4, 22))
        email = self.add_field(card, "Email")
        password = self.add_field(card, "Password", show="*")

        def login(event=None):
            address = email.get().strip().lower()
            try:
                user = A.loui(address, password.get())
            except OSError as error:
                messagebox.showerror("Could not log in", f"Unable to read account data:\n{error}")
                return
            if user:
                self.user_email = user.lower()
                self.show_dashboard()
            else:
                messagebox.showerror("Login failed", "The email or password is incorrect.")

        self.button(card, "Log in", login, width=32).pack(fill="x", pady=(10, 0))
        password.bind("<Return>", login)
        email.focus_set()

    def add_field(self, parent, title, show=None):
        self.label(parent, title, bg=COLORS["surface"], fg=COLORS["text"],
                   font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 5))
        entry = tk.Entry(
            parent,
            show=show,
            width=38,
            relief="flat",
            bg=COLORS["background"],
            fg=COLORS["text"],
            insertbackground=COLORS["burgundy"],
            font=("Segoe UI", 11),
        )
        entry.pack(fill="x", ipady=9, pady=(0, 14))
        return entry

    def open_registration(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Create an account")
        dialog.geometry("440x470")
        dialog.resizable(False, False)
        dialog.configure(bg=COLORS["background"])
        dialog.transient(self.root)
        dialog.grab_set()

        card = tk.Frame(dialog, bg=COLORS["surface"], padx=34, pady=28)
        card.pack(fill="both", expand=True, padx=22, pady=22)
        self.label(card, "Create your account", bg=COLORS["surface"], fg=COLORS["burgundy"],
                   font=("Segoe UI", 19, "bold")).pack(anchor="w", pady=(0, 20))
        name = self.add_field(card, "Name")
        email = self.add_field(card, "Email")
        password = self.add_field(card, "Password", show="*")

        def register():
            name_value = name.get().strip()
            address = email.get().strip().lower()
            password_value = password.get()
            if not name_value or not address or not password_value:
                messagebox.showwarning("Missing information", "Complete all fields.", parent=dialog)
                return
            if "@" not in address or "." not in address.rsplit("@", 1)[-1]:
                messagebox.showwarning("Invalid email", "Enter a valid email address.", parent=dialog)
                return
            if any("," in value or "\n" in value or "\r" in value
                   for value in (name_value, address, password_value)):
                messagebox.showwarning(
                    "Unsupported characters",
                    "Names, email addresses, and passwords cannot contain commas or line breaks.",
                    parent=dialog,
                )
                return
            for row in read_rows(USERS_FILE):
                fields = row.split(",")
                if len(fields) == 3 and fields[2].strip().lower() == address:
                    messagebox.showerror("Registration failed", "An account already uses that email.",
                                         parent=dialog)
                    return
            try:
                with USERS_FILE.open("a", encoding="utf-8") as file:
                    file.write(f"{name_value},{password_value},{address}\n")
            except OSError as error:
                messagebox.showerror("Registration failed", f"Unable to save the account:\n{error}",
                                     parent=dialog)
                return
            dialog.destroy()
            messagebox.showinfo("Account created", "You can now log in.")

        self.button(card, "Create account", register).pack(fill="x", pady=(6, 0))

    def show_dashboard(self):
        self.page = "dashboard"
        self.clear()
        shell = tk.Frame(self.root, bg=COLORS["background"])
        shell.pack(fill="both", expand=True)
        sidebar = tk.Frame(shell, bg=COLORS["burgundy"], width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        self.label(sidebar, "OFFLINE MAIL", bg=COLORS["burgundy"], fg=COLORS["white"],
                   font=("Segoe UI", 15, "bold")).pack(anchor="w", padx=23, pady=(28, 4))
        self.label(sidebar, self.user_email, bg=COLORS["burgundy"], fg="#D9C1CA",
                   font=("Segoe UI", 9), wraplength=175).pack(anchor="w", padx=23, pady=(0, 28))
        for text, command in (
            ("Overview", self.show_dashboard),
            ("Inbox", lambda: self.show_mailbox("inbox")),
            ("Sent", lambda: self.show_mailbox("sent")),
            ("Search", lambda: self.show_mailbox("search")),
            ("Settings", self.show_settings),
        ):
            self.button(sidebar, text, command, "sidebar", anchor="w", width=21).pack(
                fill="x", padx=12, pady=3
            )
        self.button(sidebar, "Log out", self.show_home, "sidebar", anchor="w", width=21).pack(
            side="bottom", fill="x", padx=12, pady=18
        )

        self.content = tk.Frame(shell, bg=COLORS["background"], padx=34, pady=28)
        self.content.pack(side="left", fill="both", expand=True)
        self.render_overview()

    def clear_content(self):
        for child in self.content.winfo_children():
            child.destroy()

    def heading(self, title, description):
        self.label(self.content, title, font=("Segoe UI", 23, "bold"),
                   fg=COLORS["burgundy"]).pack(anchor="w")
        self.label(self.content, description, fg=COLORS["muted"]).pack(anchor="w", pady=(4, 20))

    def summary(self):
        inbox = [mail for mail in read_emails() if mail["recipient"].lower() == self.user_email]
        sent = [mail for mail in read_emails() if mail["sender"].lower() == self.user_email]
        read_count = sum(mail["status"].lower() == "read" for mail in inbox)
        unread_count = sum(mail["status"].lower() != "read" for mail in inbox)
        return len(inbox), len(sent), read_count, unread_count

    def render_overview(self):
        self.clear_content()
        self.heading("Good to see you", "Your mail at a glance.")
        inbox_count, sent_count, read_count, unread_count = self.summary()
        cards = tk.Frame(self.content, bg=COLORS["background"])
        cards.pack(fill="x", pady=(2, 22))
        for title, value in (
            ("Received", inbox_count),
            ("Unread", unread_count),
            ("Read", read_count),
            ("Sent", sent_count),
        ):
            card = tk.Frame(cards, bg=COLORS["surface"], padx=22, pady=18)
            card.pack(side="left", fill="x", expand=True, padx=(0, 12))
            self.label(card, title, bg=COLORS["surface"], fg=COLORS["muted"]).pack(anchor="w")
            self.label(card, str(value), bg=COLORS["surface"], fg=COLORS["burgundy"],
                       font=("Segoe UI", 24, "bold")).pack(anchor="w", pady=(5, 0))

        quick = tk.Frame(self.content, bg=COLORS["surface"], padx=22, pady=20)
        quick.pack(fill="x")
        self.label(quick, "Quick actions", bg=COLORS["surface"], fg=COLORS["burgundy"],
                   font=("Segoe UI", 13, "bold")).pack(anchor="w", pady=(0, 12))
        actions = tk.Frame(quick, bg=COLORS["surface"])
        actions.pack(anchor="w")
        self.button(actions, "Compose email", self.open_compose).pack(side="left", padx=(0, 8))
        self.button(actions, "Open inbox", lambda: self.show_mailbox("inbox"), "secondary").pack(side="left")

        recent = sorted(
            [mail for mail in read_emails()
             if mail["recipient"].lower() == self.user_email or mail["sender"].lower() == self.user_email],
            key=lambda mail: mail["id"],
            reverse=True,
        )[:5]
        self.label(self.content, "Recent mail", font=("Segoe UI", 14, "bold"),
                   fg=COLORS["burgundy"]).pack(anchor="w", pady=(24, 10))
        self.render_table(self.content, recent, height=5, compact=True)

    def render_table(self, parent, emails, height=10, compact=False):
        columns = ("status", "direction", "subject", "contact", "date")
        table_frame = tk.Frame(parent, bg=COLORS["surface"])
        table_frame.pack(fill="both", expand=not compact)
        tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=height,
                            selectmode="browse")
        headings = {
            "status": ("Status", 78),
            "direction": ("Folder", 76),
            "subject": ("Subject", 220),
            "contact": ("From / To", 190),
            "date": ("Date", 145),
        }
        for column, (title, width) in headings.items():
            tree.heading(column, text=title)
            tree.column(column, width=width, minwidth=60, anchor="w")
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        tree.tag_configure("unread", foreground=COLORS["burgundy"], font=("Segoe UI", 10, "bold"))
        for mail in emails:
            is_sent = mail["sender"].lower() == self.user_email
            contact = mail["recipient"] if is_sent else mail["sender"]
            direction = "Sent" if is_sent else "Inbox"
            tree.insert(
                "",
                "end",
                iid=mail["id"],
                values=(mail["status"], direction, mail["subject"], contact, mail["timestamp"]),
                tags=("unread",) if mail["status"].lower() != "read" and not is_sent else (),
            )
        if not emails:
            tree.insert("", "end", iid="empty", values=("", "", "No emails to show", "", ""))
        return tree

    def show_mailbox(self, mode, search=""):
        self.page = mode
        self.clear_content()
        titles = {"inbox": ("Inbox", "Mail sent to your account."),
                  "sent": ("Sent", "Messages you have sent."),
                  "search": ("Search mail", "Find a message by subject, sender, recipient, or content.")}
        title, description = titles[mode]
        self.heading(title, description)

        if mode == "search":
            search_row = tk.Frame(self.content, bg=COLORS["background"])
            search_row.pack(fill="x", pady=(0, 14))
            self.search_var.set(search)
            entry = tk.Entry(search_row, textvariable=self.search_var, relief="flat",
                             bg=COLORS["surface"], fg=COLORS["text"],
                             insertbackground=COLORS["burgundy"], font=("Segoe UI", 11))
            entry.pack(side="left", fill="x", expand=True, ipady=9, padx=(0, 8))
            self.button(search_row, "Search", lambda: self.show_mailbox("search", self.search_var.get().strip())).pack(side="left")
            entry.bind("<Return>", lambda event: self.show_mailbox("search", self.search_var.get().strip()))

        emails = read_emails()
        if mode == "inbox":
            emails = [mail for mail in emails if mail["recipient"].lower() == self.user_email]
        elif mode == "sent":
            emails = [mail for mail in emails if mail["sender"].lower() == self.user_email]
        else:
            term = search.strip().lower()
            emails = [
                mail for mail in emails
                if (mail["recipient"].lower() == self.user_email or mail["sender"].lower() == self.user_email)
                and term
                and term in " ".join(
                    (mail["sender"], mail["recipient"], mail["subject"], mail["body"])
                ).lower()
            ]
        emails.reverse()
        self.visible_emails = emails
        tree = self.render_table(self.content, emails, height=8)

        detail = tk.Frame(self.content, bg=COLORS["surface"], padx=16, pady=12)
        detail.pack(fill="x", pady=(12, 0))
        details_text = tk.Text(
            detail,
            height=5,
            wrap="word",
            relief="flat",
            bg=COLORS["surface"],
            fg=COLORS["muted"],
            font=("Segoe UI", 9),
        )
        details_text.pack(fill="x")
        details_text.insert("1.0", "Select a message to preview it.")
        details_text.config(state="disabled")

        def show_selected(_event=None):
            selection = tree.selection()
            if not selection or selection[0] == "empty":
                return
            selected = next((mail for mail in emails if mail["id"] == selection[0]), None)
            if selected:
                details_text.config(state="normal", fg=COLORS["text"])
                details_text.delete("1.0", "end")
                details_text.insert(
                    "1.0",
                    f"Subject: {selected['subject']}\n"
                    f"From: {selected['sender']}    To: {selected['recipient']}\n"
                    f"Date: {selected['timestamp']}\n\n{selected['body']}",
                )
                details_text.config(state="disabled")

        tree.bind("<<TreeviewSelect>>", show_selected)
        controls = tk.Frame(self.content, bg=COLORS["background"])
        controls.pack(fill="x", pady=(12, 0))
        if mode in ("inbox", "search"):
            self.button(controls, "Mark selected read", lambda: self.mark_selected(tree), "secondary").pack(side="left", padx=(0, 8))
            self.button(controls, "Mark all read", self.mark_all_read, "secondary").pack(side="left", padx=(0, 8))
        self.button(controls, "Delete selected", lambda: self.delete_selected(tree), "danger").pack(side="left")
        if mode == "inbox":
            self.button(controls, "Compose", self.open_compose).pack(side="right")

    def selected_mail(self, tree):
        selection = tree.selection()
        if not selection or selection[0] == "empty":
            messagebox.showinfo("Select a message", "Choose a message first.")
            return None
        return next((mail for mail in self.visible_emails if mail["id"] == selection[0]), None)

    def update_email_rows(self, transform):
        rows = read_rows(EMAILS_FILE)
        updated = []
        for row in rows:
            fields = row.split(",", 6)
            if len(fields) != 7:
                updated.append(row)
                continue
            updated.append(transform(fields))
        try:
            with EMAILS_FILE.open("w", encoding="utf-8") as file:
                file.writelines(row + "\n" for row in updated)
        except OSError as error:
            messagebox.showerror("Could not update mail", f"Unable to save email data:\n{error}")
            return False
        return True

    def mark_selected(self, tree):
        mail = self.selected_mail(tree)
        if not mail:
            return
        if mail["recipient"].lower() != self.user_email:
            messagebox.showinfo("Not an inbox message", "Only received messages can be marked as read.")
            return

        def mark(fields):
            if fields[0] == mail["id"] and fields[3].lower() == self.user_email:
                fields[1] = "Read"
            return ",".join(fields)

        if self.update_email_rows(mark):
            self.show_mailbox(self.page, self.search_var.get() if self.page == "search" else "")

    def mark_all_read(self):
        def mark(fields):
            if fields[3].lower() == self.user_email:
                fields[1] = "Read"
            return ",".join(fields)

        if self.update_email_rows(mark):
            self.show_mailbox("inbox")

    def delete_selected(self, tree):
        mail = self.selected_mail(tree)
        if not mail:
            return
        if not messagebox.askyesno("Delete email", f"Delete “{mail['subject']}”?"):
            return

        def keep(fields):
            if (fields[0] == mail["id"] and
                    (fields[2].lower() == self.user_email or fields[3].lower() == self.user_email)):
                return None
            return ",".join(fields)

        rows = read_rows(EMAILS_FILE)
        updated = []
        for row in rows:
            fields = row.split(",", 6)
            if len(fields) == 7:
                result = keep(fields)
                if result is not None:
                    updated.append(result)
            else:
                updated.append(row)
        try:
            with EMAILS_FILE.open("w", encoding="utf-8") as file:
                file.writelines(row + "\n" for row in updated)
        except OSError as error:
            messagebox.showerror("Could not delete email", f"Unable to save email data:\n{error}")
            return
        self.show_mailbox(self.page, self.search_var.get() if self.page == "search" else "")

    def open_compose(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Compose email")
        dialog.geometry("560x510")
        dialog.minsize(500, 450)
        dialog.configure(bg=COLORS["background"])
        dialog.transient(self.root)
        dialog.grab_set()

        form = tk.Frame(dialog, bg=COLORS["surface"], padx=26, pady=22)
        form.pack(fill="both", expand=True, padx=18, pady=18)
        self.label(form, "New message", bg=COLORS["surface"], fg=COLORS["burgundy"],
                   font=("Segoe UI", 19, "bold")).pack(anchor="w", pady=(0, 16))
        recipient = self.add_field(form, "To")
        subject = self.add_field(form, "Subject")
        self.label(form, "Message", bg=COLORS["surface"], fg=COLORS["text"],
                   font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 5))
        body = tk.Text(form, height=8, wrap="word", relief="flat", bg=COLORS["background"],
                       fg=COLORS["text"], insertbackground=COLORS["burgundy"],
                       font=("Segoe UI", 10), padx=9, pady=8)
        body.pack(fill="both", expand=True)

        def send():
            address = recipient.get().strip().lower()
            subject_text = subject.get().strip()
            body_text = body.get("1.0", "end-1c").strip().replace("\r", " ").replace("\n", " ")
            if not address or not subject_text or not body_text:
                messagebox.showwarning("Missing information", "Complete all email fields.", parent=dialog)
                return
            if address == self.user_email:
                messagebox.showwarning("Invalid recipient", "You cannot email yourself.", parent=dialog)
                return
            if "," in subject_text or "," in body_text:
                messagebox.showwarning(
                    "Unsupported character",
                    "The current email file format does not support commas in a subject or message.",
                    parent=dialog,
                )
                return
            user_exists = any(
                len(row.split(",")) == 3 and row.split(",")[2].strip().lower() == address
                for row in read_rows(USERS_FILE)
            )
            if not user_exists:
                messagebox.showerror("Recipient not found", "No account exists for that email.", parent=dialog)
                return
            email_ids = []
            for mail in read_emails():
                try:
                    email_ids.append(int(mail["id"]))
                except ValueError:
                    continue
            email_id = max(email_ids, default=0) + 1
            timestamp = datetime.now().strftime("%d-%m-%Y %I:%M %p")
            try:
                with EMAILS_FILE.open("a", encoding="utf-8") as file:
                    file.write(
                        f"{email_id},Unread,{self.user_email},{address},"
                        f"{subject_text},{body_text},{timestamp}\n"
                    )
            except OSError as error:
                messagebox.showerror("Could not send", f"Unable to save this email:\n{error}", parent=dialog)
                return
            dialog.destroy()
            messagebox.showinfo("Email sent", f"Your email was sent to {address}.")
            if self.page in ("inbox", "sent", "search"):
                self.show_mailbox(self.page, self.search_var.get() if self.page == "search" else "")
            elif self.page == "dashboard":
                self.render_overview()

        self.button(form, "Send email", send).pack(anchor="e", pady=(14, 0))
        recipient.focus_set()

    def show_settings(self):
        self.page = "settings"
        self.clear_content()
        self.heading("Settings", "Manage your account.")
        password_card = tk.Frame(self.content, bg=COLORS["surface"], padx=22, pady=20)
        password_card.pack(fill="x", pady=(0, 14))
        self.label(password_card, "Change password", bg=COLORS["surface"],
                   fg=COLORS["burgundy"], font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(0, 14))
        current = self.add_field(password_card, "Current password", show="*")
        new = self.add_field(password_card, "New password", show="*")
        confirm = self.add_field(password_card, "Confirm new password", show="*")
        self.button(password_card, "Update password", lambda: self.change_password(
            current.get(), new.get(), confirm.get())).pack(anchor="w")

        delete_card = tk.Frame(self.content, bg=COLORS["surface"], padx=22, pady=20)
        delete_card.pack(fill="x")
        self.label(delete_card, "Delete account", bg=COLORS["surface"],
                   fg=COLORS["danger"], font=("Segoe UI", 14, "bold")).pack(anchor="w")
        self.label(delete_card, "This permanently removes your account and its emails.",
                   bg=COLORS["surface"], fg=COLORS["muted"]).pack(anchor="w", pady=(5, 12))
        self.button(delete_card, "Delete account", self.delete_account, "danger").pack(anchor="w")

    def change_password(self, current, new, confirm):
        if not current or not new or not confirm:
            messagebox.showwarning("Missing information", "Complete all password fields.")
            return
        if new != confirm:
            messagebox.showerror("Passwords do not match", "Enter the same new password twice.")
            return
        if "," in new or "\n" in new or "\r" in new:
            messagebox.showwarning("Unsupported characters", "The password cannot contain commas or line breaks.")
            return

        rows = read_rows(USERS_FILE)
        updated = []
        changed = False
        for row in rows:
            fields = row.split(",")
            if len(fields) == 3 and fields[2].strip().lower() == self.user_email:
                if fields[1] != current:
                    messagebox.showerror("Incorrect password", "The current password is incorrect.")
                    return
                fields[1] = new
                changed = True
                updated.append(",".join(fields))
            else:
                updated.append(row)
        if not changed:
            messagebox.showerror("Account not found", "Could not find your account data.")
            return
        try:
            with USERS_FILE.open("w", encoding="utf-8") as file:
                file.writelines(row + "\n" for row in updated)
        except OSError as error:
            messagebox.showerror("Could not update password", f"Unable to save account data:\n{error}")
            return
        messagebox.showinfo("Password updated", "Your password was changed.")
        self.show_settings()

    def delete_account(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Delete account")
        dialog.geometry("390x240")
        dialog.resizable(False, False)
        dialog.configure(bg=COLORS["background"])
        dialog.transient(self.root)
        dialog.grab_set()
        card = tk.Frame(dialog, bg=COLORS["surface"], padx=24, pady=22)
        card.pack(fill="both", expand=True, padx=16, pady=16)
        self.label(card, "Confirm account deletion", bg=COLORS["surface"],
                   fg=COLORS["danger"], font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(0, 12))
        password = self.add_field(card, "Password", show="*")
        self.label(card, "Type DELETE to confirm", bg=COLORS["surface"], fg=COLORS["muted"]).pack(anchor="w")
        confirmation = tk.Entry(card, relief="flat", bg=COLORS["background"],
                                fg=COLORS["text"], font=("Segoe UI", 10))
        confirmation.pack(fill="x", ipady=7, pady=(5, 12))

        def confirm_delete():
            if confirmation.get() != "DELETE":
                messagebox.showwarning("Confirmation required", "Type DELETE exactly to confirm.", parent=dialog)
                return
            users = read_rows(USERS_FILE)
            matched = any(
                len(row.split(",")) == 3
                and row.split(",")[2].strip().lower() == self.user_email
                and row.split(",")[1] == password.get()
                for row in users
            )
            if not matched:
                messagebox.showerror("Incorrect password", "The password is incorrect.", parent=dialog)
                return
            try:
                with USERS_FILE.open("w", encoding="utf-8") as file:
                    file.writelines(
                        row + "\n" for row in users
                        if not (len(row.split(",")) == 3
                                and row.split(",")[2].strip().lower() == self.user_email)
                    )
                with EMAILS_FILE.open("w", encoding="utf-8") as file:
                    file.writelines(
                        row + "\n" for row in read_rows(EMAILS_FILE)
                        if len(row.split(",", 6)) != 7
                        or (row.split(",", 6)[2].lower() != self.user_email
                            and row.split(",", 6)[3].lower() != self.user_email)
                    )
            except OSError as error:
                messagebox.showerror("Could not delete account", f"Unable to update account data:\n{error}",
                                     parent=dialog)
                return
            dialog.destroy()
            messagebox.showinfo("Account deleted", "Your account and related emails were deleted.")
            self.show_home()

        self.button(card, "Delete permanently", confirm_delete, "danger").pack(anchor="w")


def main():
    root = tk.Tk()
    EmailClient(root)
    root.mainloop()


if __name__ == "__main__":
    main()
