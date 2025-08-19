import tkinter as tk
from tkinter import Menu, Toplevel, messagebox
from tkinter.font import Font
from tkinter import ttk  # Import ttk for Notebook
from PIL import Image, ImageTk
import mysql.connector  # Import MySQL connector
from tkinter import Toplevel, simpledialog
from datetime import datetime, timedelta
import time

user_info = {}

# Function to connect to MySQL database
def connect_db():
    return mysql.connector.connect(
        host="localhost",  # Database host (e.g., "localhost")
        user="root",  # MySQL username
        password="#Sanjeedha@17",  # MySQL password
        database="ecommerce_db"  # Database name
    )

# Placeholder handler for search bar
def on_entry_click(event, entry):
    if entry.get() == 'Search for products, brands and more...':
        entry.delete(0, "end")
        entry.insert(0, '')
        entry.config(fg='black')

def on_focusout(event, entry):
    if entry.get() == '':
        entry.insert(0, 'Search for products, brands and more...')
        entry.config(fg='grey')

# Function to retrieve user profile from the database
def get_user_profile(username):
    db = connect_db()
    if db:
        cursor = db.cursor()
        query = "SELECT username, gender, phone, email FROM users WHERE username = %s"
        cursor.execute(query, (username,))
        profile = cursor.fetchone()
        cursor.close()
        db.close()
        return profile
    return None

# Function to update user profile in the database
def update_user_profile(username, new_gender, new_phone, new_email):
    db = connect_db()
    if db:
        cursor = db.cursor()
        query = """UPDATE users 
                   SET gender = %s, phone = %s, email = %s
                   WHERE username = %s"""
        cursor.execute(query, (new_gender, new_phone, new_email, username))
        db.commit()
        cursor.close()
        db.close()
        return True
    return False

# Function to open Edit Profile window
def open_edit_profile_window(username, current_gender, current_phone, current_email):
    edit_window = tk.Toplevel(root)
    edit_window.title("Edit Profile")
    edit_window.geometry("400x400")
    edit_window.configure(bg="#34495E")  # Darker background for editing

    # Styling options for labels and buttons
    label_font = ("Helvetica", 12)
    entry_font = ("Helvetica", 12)
    button_font = ("Helvetica", 12)
    label_fg = "#ECF0F1"  # Light foreground color
    button_bg = "#2ECC71"  # Green button background
    button_fg = "#ECF0F1"  # Light button foreground

    # Labels and Entry fields for editing
    tk.Label(edit_window, text="Gender:", font=label_font, fg=label_fg, bg="#34495E").pack(pady=10)
    gender_entry = ttk.Combobox(edit_window, font=entry_font, values=["Male", "Female", "Other"])
    gender_entry.set(current_gender)
    gender_entry.pack(pady=10)

    tk.Label(edit_window, text="Phone:", font=label_font, fg=label_fg, bg="#34495E").pack(pady=10)
    phone_entry = tk.Entry(edit_window, font=entry_font)
    phone_entry.insert(0, current_phone)
    phone_entry.pack(pady=10)

    tk.Label(edit_window, text="Email:", font=label_font, fg=label_fg, bg="#34495E").pack(pady=10)
    email_entry = tk.Entry(edit_window, font=entry_font)
    email_entry.insert(0, current_email)
    email_entry.pack(pady=10)

    # Save changes button
    def save_changes():
        new_gender = gender_entry.get()
        new_phone = phone_entry.get()
        new_email = email_entry.get()

        # Update the profile in the database
        if update_user_profile(username, new_gender, new_phone, new_email):
            messagebox.showinfo("Success", "Profile updated successfully!")
            edit_window.destroy()  # Close the edit window after updating
        else:
            messagebox.showerror("Error", "Failed to update profile.")

    save_button = tk.Button(edit_window, text="Save Changes", command=save_changes, 
                            font=button_font, bg=button_bg, fg=button_fg)
    save_button.pack(pady=20)

def open_profile_window(username="Ramesh"):
    profile = get_user_profile(username)
    if profile:
        username, gender, phone, email = profile
        profile_window = tk.Toplevel(root)
        profile_window.title("My Profile")
        profile_window.geometry("400x400")
        profile_window.configure(bg="#2C3E50")  # Dark background color

        # Styling options for labels and buttons
        label_font = ("Helvetica", 14, "bold")
        label_fg = "#ECF0F1"  # Light foreground color
        button_font = ("Helvetica", 12)
        button_bg = "#E74C3C"  # Red button background
        button_fg = "#ECF0F1"  # Light button foreground

        # Add labels for user information
        tk.Label(profile_window, text="Username: " + username, font=label_font, fg=label_fg, bg="#2C3E50").pack(pady=10)
        tk.Label(profile_window, text="Gender: " + gender, font=label_font, fg=label_fg, bg="#2C3E50").pack(pady=10)
        tk.Label(profile_window, text="Email: " + email, font=label_font, fg=label_fg, bg="#2C3E50").pack(pady=10)
        tk.Label(profile_window, text="Phone: " + phone, font=label_font, fg=label_fg, bg="#2C3E50").pack(pady=10)

        # Button to close the profile window
        close_button = tk.Button(profile_window, text="Close", command=profile_window.destroy, 
                                 font=button_font, bg=button_bg, fg=button_fg, 
                                 activebackground="#C0392B", activeforeground="#ECF0F1")
        close_button.pack(pady=20)

        # Button to open Edit Profile window
        edit_button = tk.Button(profile_window, text="Edit Profile", font=button_font, 
                                bg=button_bg, fg=button_fg, 
                                activebackground="#C0392B", activeforeground="#ECF0F1",
                                command=lambda: open_edit_profile_window(username, gender, phone, email))
        edit_button.pack(pady=10)

        # Logout button (placeholder functionality)
        logout_button = tk.Button(profile_window, text="Logout", font=button_font, 
                                  bg=button_bg, fg=button_fg, 
                                  activebackground="#C0392B", activeforeground="#ECF0F1")
        logout_button.pack(pady=10)

    else:
        messagebox.showerror("Error", "User profile not found.")

# Function to create the login/register window
def open_login_register_window():
    login_register_window = tk.Toplevel(root)
    login_register_window.geometry("1200x800")
    login_register_window.title("Login/Register")

    # Frame for the blue side (design part)
    blue_frame = tk.Frame(login_register_window, bg='#2874f0', width=400)
    blue_frame.pack(side=tk.LEFT, fill=tk.Y)

    # Text on the blue side
    login_text = tk.Label(blue_frame, text="Login", font=("Helvetica", 36, "bold"), bg='#2874f0', fg='white')
    login_text.pack(pady=20)

    # Additional text
    info_text = tk.Label(blue_frame, text="Get access to your Orders,\nWishlist and Recommendations", font=("Helvetica", 14), bg='#2874f0', fg='white')
    info_text.pack(pady=10)

    # Insert image at the bottom of the blue side
    image_path = "logo.png" # Replace with the path to your image
    image = Image.open(image_path)
    image = image.resize((300, 200), Image.Resampling.LANCZOS)  # Resize as needed
    photo = ImageTk.PhotoImage(image)
    image_label = tk.Label(blue_frame, image=photo, bg='#2874f0')
    image_label.image = photo  # Keep a reference
    image_label.pack(side=tk.BOTTOM, pady=20)

    # Tabs for Login and Register on the white side
    white_frame = tk.Frame(login_register_window, bg='white')
    white_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
    tab_control = ttk.Notebook(white_frame)

    # Login Tab
    login_frame = ttk.Frame(tab_control)
    tab_control.add(login_frame, text="Login")

    # Register Tab
    register_frame = ttk.Frame(tab_control)
    tab_control.add(register_frame, text="Register")

    tab_control.pack(expand=1, fill="both")

    # Register Form (on Register Tab)
    tk.Label(register_frame, text="Username:", bg='white').grid(row=0, column=0, padx=10, pady=10)
    username_entry = tk.Entry(register_frame)
    username_entry.grid(row=0, column=1, padx=10, pady=10)

    tk.Label(register_frame, text="Gender:", bg='white').grid(row=1, column=0, padx=10, pady=10)
    gender_var = tk.StringVar(value="Male")
    gender_menu = ttk.Combobox(register_frame, textvariable=gender_var, values=["Male", "Female", "Other"])
    gender_menu.grid(row=1, column=1, padx=10, pady=10)

    tk.Label(register_frame, text="Email:", bg='white').grid(row=2, column=0, padx=10, pady=10)
    email_entry = tk.Entry(register_frame)
    email_entry.grid(row=2, column=1, padx=10, pady=10)

    tk.Label(register_frame, text="Phone Number:", bg='white').grid(row=3, column=0, padx=10, pady=10)
    phone_entry = tk.Entry(register_frame)
    phone_entry.grid(row=3, column=1, padx=10, pady=10)

    tk.Label(register_frame, text="Password:", bg='white').grid(row=4, column=0, padx=10, pady=10)
    password_entry = tk.Entry(register_frame, show="*")
    password_entry.grid(row=4, column=1, padx=10, pady=10)

    def register_user():
        # Get user input
        username = username_entry.get()
        gender = gender_var.get()
        email = email_entry.get()
        phone = phone_entry.get()
        password = password_entry.get()

        # Save to MySQL database
        try:
            db = connect_db()
            cursor = db.cursor()
            cursor.execute("INSERT INTO users (username, gender, email, phone, password) VALUES (%s, %s, %s, %s, %s)",
                           (username, gender, email, phone, password))
            db.commit()
            db.close()
            messagebox.showinfo("Success", "User registered successfully!")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error: {err}")

    # Register button
    register_button = tk.Button(register_frame, text="Register", command=register_user, bg='orange', fg='white')
    register_button.grid(row=5, column=0, columnspan=2, pady=10)

    # Login Form (on Login Tab)
    tk.Label(login_frame, text="Enter Email/Mobile Number:", font=("Arial", 16), bg='white').grid(row=0, column=0, padx=10, pady=10)
    login_email_phone_entry = tk.Entry(login_frame, font=("Arial", 14))
    login_email_phone_entry.grid(row=0, column=1, padx=10, pady=10)

    tk.Label(login_frame, text="Password:", font=("Arial", 16), bg='white').grid(row=1, column=0, padx=10, pady=10)
    login_password_entry = tk.Entry(login_frame, show="*", font=("Arial", 14))
    login_password_entry.grid(row=1, column=1, padx=10, pady=10)

    def login_user():
        # Get user input
        email_phone = login_email_phone_entry.get()
        password = login_password_entry.get()

        # Check with MySQL database
        try:
            db = connect_db()
            cursor = db.cursor()
            cursor.execute("SELECT username, gender, email, phone FROM users WHERE (email=%s OR phone=%s) AND password=%s",
                           (email_phone, email_phone, password))
            user = cursor.fetchone()
            db.close()
            if user:
                # Show home page and update profile info in the menu
                messagebox.showinfo("Login Success", f"Welcome {user[0]}!")
                login_register_window.destroy()
                # update_profile_menu(user)
            else:
                messagebox.showerror("Error", "Invalid login credentials!")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error: {err}")

    # Login button
    login_button = tk.Button(login_frame, text="Login", command=login_user, bg='orange', fg='white')
    login_button.grid(row=2, column=0, columnspan=2, pady=10)

# Function to open Rewards window
def open_rewards_window():
    rewards_window = tk.Toplevel(root)
    rewards_window.title("Rewards")
    rewards_window.geometry("600x500")
    rewards_window.configure(bg="#EAECEE")

    # Header Label
    header_label = tk.Label(rewards_window, text="Your Rewards", font=("Arial", 20, "bold"), bg="#2C3E50", fg="white", padx=10, pady=10)
    header_label.pack(fill="x")

    # Reward items with images
    rewards = [
        {"name": "Reward 1", "image": "rewards.png"},
        {"name": "Reward 2", "image": "rewards.png"},
        {"name": "Reward 3", "image": "rewards.png"},
    ]

    # Main frame for rewards
    rewards_frame = tk.Frame(rewards_window, bg="#EAECEE")
    rewards_frame.pack(padx=20, pady=20, fill="both", expand=True)

    # Loop through rewards and add to the window using grid
    row = 0
    col = 0
    for reward in rewards:
        reward_image = Image.open(reward["image"]).resize((120, 120), Image.Resampling.LANCZOS)
        reward_photo = ImageTk.PhotoImage(reward_image)

        reward_frame = tk.Frame(rewards_frame, bg="#FFFFFF", bd=2, relief="groove")
        reward_frame.grid(row=row, column=col, padx=20, pady=20)

        tk.Label(reward_frame, text=reward["name"], font=("Arial", 14, "bold"), bg="#FFFFFF").pack(side="top", pady=5)
        tk.Label(reward_frame, image=reward_photo, bg="#FFFFFF").pack(side="top")
        
        # Keep reference to the image to avoid garbage collection
        reward_frame.reward_photo = reward_photo

        col += 1
        if col > 2:  # Change layout to 3 columns per row
            col = 0
            row += 1

    # Close button
    close_button = tk.Button(rewards_window, text="Close", command=rewards_window.destroy, bg="#3498DB", fg="white", font=("Arial", 12), bd=0, padx=10, pady=5)
    close_button.pack(pady=20)

# List to keep track of cart items
cart_items = []
orders = []  # To keep track of completed orders

# Function to open a new orders window
def open_orders_window():
    orders_window = Toplevel()
    orders_window.title("Your Orders")
    orders_window.geometry("400x300")

    # Display the items in the orders window
    if orders:
        order_label = tk.Label(orders_window, text="Your Orders:", font=("Arial", 14))
        order_label.pack(pady=10)

        for order in orders:
            customer_label = tk.Label(orders_window, text=f"Name: {order['name']}, Phone: {order['phone']}, Address: {order['address']}, Payment: {order['payment_method']}", font=("Arial", 12))
            customer_label.pack(pady=5)

            for item in order['items']:
                item_label = tk.Label(orders_window, text=f"  {item[0]} - ₹{item[1]}", font=("Arial", 12))
                item_label.pack(pady=2)

            delivery_label = tk.Label(orders_window, text=f"Estimated Delivery Date: {order['delivery_date']}", font=("Arial", 12), fg="green")
            delivery_label.pack(pady=5)

            # Add tracking button
            track_button = tk.Button(orders_window, text="Track Order", font=("Arial", 12), command=lambda order=order: track_order(order))
            track_button.pack(pady=10)

            separator = tk.Label(orders_window, text="------------------", font=("Arial", 10))
            separator.pack(pady=5)

    else:
        label = tk.Label(orders_window, text="No orders to display", font=("Arial", 14))
        label.pack(pady=20)

# Login dropdown menu handler
def show_login_menu(event=None):
    login_menu = tk.Menu(root, tearoff=0, font=("Arial", 14), bg="white")
    
    # Load icons for login menu items
    signup_icon = Image.open("sign up.png").resize((20, 20), Image.Resampling.LANCZOS)
    signup_photo = ImageTk.PhotoImage(signup_icon)

    profile_icon = Image.open("myprofile.png").resize((20, 20), Image.Resampling.LANCZOS)
    profile_photo = ImageTk.PhotoImage(profile_icon)

    flipkart_plus_icon = Image.open("flipkartplus.png").resize((20, 20), Image.Resampling.LANCZOS)
    flipkart_plus_photo = ImageTk.PhotoImage(flipkart_plus_icon)

    orders_icon = Image.open("orders icon.png").resize((20, 20), Image.Resampling.LANCZOS)
    orders_photo = ImageTk.PhotoImage(orders_icon)

    wishlist_icon = Image.open("wishlist.png").resize((20, 20), Image.Resampling.LANCZOS)
    wishlist_photo = ImageTk.PhotoImage(wishlist_icon)

    rewards_icon = Image.open("rewards.png").resize((20, 20), Image.Resampling.LANCZOS)
    rewards_photo = ImageTk.PhotoImage(rewards_icon)

    # Adding menu items with icons
    login_menu.add_command(label="New Customer? Sign Up", image=signup_photo, compound='left', font=("Arial", 14),command=open_login_register_window)
    login_menu.add_command(label="My Profile", image=profile_photo, compound='left', font=("Arial", 14),command=open_profile_window)
    login_menu.add_command(label="Flipkart Plus Zone", image=flipkart_plus_photo, compound='left', font=("Arial", 14))
    login_menu.add_command(label="Orders", image=orders_photo, compound='left', font=("Arial", 14),command=open_orders_window)
    login_menu.add_command(label="Wishlist", image=wishlist_photo, compound='left', font=("Arial", 14))
    login_menu.add_command(label="Rewards", image=rewards_photo, compound='left', font=("Arial", 14),command=open_rewards_window)

    # Keep references to the images to avoid garbage collection
    login_menu.signup_photo = signup_photo
    login_menu.profile_photo = profile_photo
    login_menu.flipkart_plus_photo = flipkart_plus_photo
    login_menu.orders_photo = orders_photo
    login_menu.wishlist_photo = wishlist_photo
    login_menu.rewards_photo = rewards_photo

    login_menu.tk_popup(event.x_root, event.y_root)

def show_notifications_window():
    notification_window = Toplevel(root)  # Create a new window
    notification_window.title("Notifications")
    notification_window.geometry("400x300")
    notification_window.configure(bg="#ffffff")  # White background

    notification_label = tk.Label(notification_window, text="Your Notifications", font=("Arial", 16, "bold"), bg="#ffffff", fg="#333333")
    notification_label.pack(pady=20)

    # Example notifications
    notifications = [
        "🔔 New offers available!",
        "📦 Your order has been shipped.",
        "🔄 Item is back in stock."
    ]

    for notification in notifications:
        notif_label = tk.Label(notification_window, text=notification, font=("Arial", 12), bg="#ffffff", fg="#555555")
        notif_label.pack(anchor='w', padx=20, pady=5)

    close_button = tk.Button(notification_window, text="Close", command=notification_window.destroy, bg="#007bff", fg="white", font=("Arial", 12))
    close_button.pack(pady=20)

def show_customer_care_window():
    customer_care_window = Toplevel(root)  # Create a new window
    customer_care_window.title("Customer Care")
    customer_care_window.geometry("400x300")
    customer_care_window.configure(bg="#ffffff")  # White background

    care_label = tk.Label(customer_care_window, text="24x7 Customer Care", font=("Arial", 16, "bold"), bg="#ffffff", fg="#333333")
    care_label.pack(pady=20)

    # Example customer care details
    details = [
        "📞 Phone: 1800-123-4567",
        "✉️ Email: support@example.com",
        "💬 Live Chat: Available on the website."
    ]

    for detail in details:
        detail_label = tk.Label(customer_care_window, text=detail, font=("Arial", 12), bg="#ffffff", fg="#555555")
        detail_label.pack(anchor='w', padx=20, pady=5)

    close_button = tk.Button(customer_care_window, text="Close", command=customer_care_window.destroy, bg="#007bff", fg="white", font=("Arial", 12))
    close_button.pack(pady=20)

def show_notification_menu(event=None):
    notification_menu = tk.Menu(root, tearoff=0)
    notification_menu.add_command(label="Notifications", font=("Arial", 14), command=show_notifications_window)  # Bind to new function
    notification_menu.add_command(label="24x7 Customer Care", font=("Arial", 14), command=show_customer_care_window)  # Bind to new function
    notification_menu.tk_popup(event.x_root, event.y_root)

# Image slider functionality
class ImageSlider:
    def __init__(self, parent, image_files):
        self.parent = parent
        self.image_files = image_files
        self.current_image = 0

        # Create Canvas for image display
        self.canvas = tk.Canvas(parent, width=1200, height=200)
        self.canvas.pack()

        # Load images
        self.images = [ImageTk.PhotoImage(Image.open(img).resize((1200, 200), Image.Resampling.LANCZOS)) for img in self.image_files]

        # Display the first image
        self.image_on_canvas = self.canvas.create_image(0, 0, anchor=tk.NW, image=self.images[self.current_image])

        # Create buttons
        self.prev_button = tk.Button(parent, text="<< Previous", command=self.show_previous)
        self.prev_button.pack(side=tk.LEFT)

        self.next_button = tk.Button(parent, text="Next >>", command=self.show_next)
        self.next_button.pack(side=tk.RIGHT)

        # Start image slide show
        self.update_slider()

    def show_next(self):
        self.current_image = (self.current_image + 1) % len(self.images)
        self.update_image()

    def show_previous(self):
        self.current_image = (self.current_image - 1) % len(self.images)
        self.update_image()

    def update_image(self):
        self.canvas.itemconfig(self.image_on_canvas, image=self.images[self.current_image])

    def update_slider(self):
        self.show_next()
        self.parent.after(3000, self.update_slider)  # Change image every 3000ms (3 seconds)

# Categories Section
def create_categories_section(parent):
    categories_frame = tk.Frame(parent, bg="main_bg")
    categories_frame.pack(pady=20)

    categories = [
        ("Grocery", "grocery.png"),
        ("Mobiles", "mobiles.png"),
        ("Fashion", "fashion.png"),
        ("Electronics","electronics.png"),
        ("Home & Furnitures", "home.png"),
        ("Appliances", "appliances.png"),
        ("Flight Bookings", "flight.png"),
        ("Toys & More", "toys.png"),
        ("Two Wheelers", "two wheelers.png")
    ]

    # Using pack layout for categories in one line
    for category_name, category_icon in categories:
        category_frame = tk.Frame(categories_frame, bg="main_bg")
        category_frame.pack(side=tk.LEFT, padx=20, pady=10)  # Pack to the left for a horizontal layout

        # Load category icon
        icon_image = Image.open(category_icon)
        icon_image = icon_image.resize((60, 60), Image.Resampling.LANCZOS)  # Adjust size for better appearance
        icon_photo = ImageTk.PhotoImage(icon_image)

        icon_label = tk.Label(category_frame, image=icon_photo, bg="main_bg")
        icon_label.image = icon_photo  # Keep a reference to avoid garbage collection
        icon_label.pack()

        category_label = tk.Label(category_frame, text=category_name, font="text_font", bg="main_bg", fg="text_color")
        category_label.pack()

# Product section functionality
def create_product_section(parent):
    product_frame = tk.Frame(parent, bg="white")
    product_frame.pack(pady=20)

    products = [
        ("Bag","499", "bags.png"),
        ("Camera","13,459", "camera.png"),
        ("Cycle", "19,999", "cycle.png"),
        ("Dry fruit", "449", "dry fruits.png"),
        ("Dumbell", "399", "gym.png"),
        ("Mobile"," 18,999", "mobile.png"),
        ("Chudi"," 999", "chudi.png"),
        ("Saree"," 2,999", "saree.png")
    ]

    for product_name, product_price, product_image in products:
        prod_frame = tk.Frame(product_frame, bg="white", borderwidth=2, relief="groove")
        prod_frame.pack(side=tk.LEFT, padx=10, pady=10)

        # Load product image
        img = Image.open(product_image).resize((100, 100), Image.Resampling.LANCZOS)
        img_photo = ImageTk.PhotoImage(img)

        img_label = tk.Label(prod_frame, image=img_photo)
        img_label.image = img_photo  # Keep a reference to avoid garbage collection
        img_label.pack()

        name_label = tk.Label(prod_frame, text=product_name, font=("Arial", 12), bg="white")
        name_label.pack()

        price_label = tk.Label(prod_frame, text=f"₹{product_price}", font=("Arial", 12), bg="white")
        price_label.pack()

        # Add to Cart button, adding the product to cart_items
        add_to_cart_button = tk.Button(prod_frame, text="Add to Cart", font=("Arial", 10), bg="blue", fg="white", 
                                       command=lambda name=product_name, price=product_price: add_to_cart(name, price))
        add_to_cart_button.pack(pady=5)
        
# Function to add products to cart
def add_to_cart(product_name, product_price):
    cart_items.append((product_name, product_price))
    print(f"Added to cart: {product_name} - ₹{product_price}")

# Function to calculate estimated delivery date (e.g., 3 days from now)
def get_estimated_delivery_date():
    return (datetime.now() + timedelta(days=3)).strftime("%d-%m-%Y")

# Function to simulate live tracking updates
def track_order(order):
    tracking_window = Toplevel()
    tracking_window.title("Tracking Order")
    tracking_window.geometry("400x300")

    status_label = tk.Label(tracking_window, text="Tracking your order...", font=("Arial", 14))
    status_label.pack(pady=10)

    delivery_date_label = tk.Label(tracking_window, text=f"Estimated Delivery Date: {order['delivery_date']}", font=("Arial", 12), fg="green")
    delivery_date_label.pack(pady=5)

    # Simulated order status updates
    status_messages = ["Order Confirmed", "Shipped", "Out for Delivery"]
    
    status_var = tk.StringVar(value=status_messages[0])
    live_location_var = tk.StringVar(value="Fetching live location...")

    def update_status():
        for status in status_messages:
            status_var.set(status)
            live_location_var.set(f"Location update for {status}...")
            tracking_window.update()
            time.sleep(2)  # Simulating a delay in status change

        status_var.set("Delivered!")
        live_location_var.set("Final destination reached.")

    # Display tracking status
    status_display = tk.Label(tracking_window, textvariable=status_var, font=("Arial", 12), fg="blue")
    status_display.pack(pady=5)

    # Display live location (placeholder)
    live_location_display = tk.Label(tracking_window, textvariable=live_location_var, font=("Arial", 12), fg="gray")
    live_location_display.pack(pady=5)

    # Start tracking button
    track_button = tk.Button(tracking_window, text="Start Tracking", font=("Arial", 12), command=update_status)
    track_button.pack(pady=20)

# Function to open a new cart window
def open_cart_window():
    cart_window = Toplevel()
    cart_window.title("Cart")
    cart_window.geometry("400x400")  # Set the size of the window

    # Check if the cart is empty
    if cart_items:
        label = tk.Label(cart_window, text="Your Cart:", font=("Arial", 14))
        label.pack(pady=10)

        for item in cart_items:
            item_frame = tk.Frame(cart_window)
            item_frame.pack(pady=5)

            item_label = tk.Label(item_frame, text=f"{item[0]} - ₹{item[1]}", font=("Arial", 12))
            item_label.pack(side=tk.LEFT, padx=(0, 10))

            remove_button = tk.Button(item_frame, text="Remove", command=lambda item=item: remove_from_cart(item))
            remove_button.pack(side=tk.LEFT)

        checkout_button = tk.Button(cart_window, text="Checkout", font=("Arial", 12), bg="green", fg="white", command=checkout)
        checkout_button.pack(pady=20)
    else:
        label = tk.Label(cart_window, text="Your Cart is empty", font=("Arial", 14))
        label.pack(pady=20)

# Function to remove products from cart
def remove_from_cart(item):
    cart_items.remove(item)
    print(f"Removed from cart: {item[0]} - ₹{item[1]}")
    open_cart_window()  # Refresh cart window to reflect changes

# Function to create a custom checkout dialog
def checkout():
    # Create a new window to collect user details
    checkout_window = Toplevel()
    checkout_window.title("Checkout")
    checkout_window.geometry("300x400")

    tk.Label(checkout_window, text="Enter your details", font=("Arial", 14)).pack(pady=10)

    # Name
    tk.Label(checkout_window, text="Name:", font=("Arial", 12)).pack()
    name_entry = tk.Entry(checkout_window)
    name_entry.pack(pady=5)

    # Phone
    tk.Label(checkout_window, text="Phone Number:", font=("Arial", 12)).pack()
    phone_entry = tk.Entry(checkout_window)
    phone_entry.pack(pady=5)

    # Address
    tk.Label(checkout_window, text="Address:", font=("Arial", 12)).pack()
    address_entry = tk.Entry(checkout_window)
    address_entry.pack(pady=5)

    # Payment Method (COD / Online Payment)
    tk.Label(checkout_window, text="Payment Method (COD / Online):", font=("Arial", 12)).pack()
    payment_entry = tk.Entry(checkout_window)
    payment_entry.pack(pady=5)

    # Function to handle the submission of data
    def submit_order():
        name = name_entry.get()
        phone = phone_entry.get()
        address = address_entry.get()
        payment_method = payment_entry.get()

        if name and phone and address and payment_method:
            # Store the order details
            order_details = {
                "name": name,
                "phone": phone,
                "address": address,
                "payment_method": payment_method,
                "items": cart_items.copy(),  # Copy current cart items
                "delivery_date": get_estimated_delivery_date()  # Add estimated delivery date
            }
            orders.append(order_details)

            print(f"Order placed: {order_details}")  # For debug purposes
            checkout_window.destroy()  # Close the checkout window
            open_orders_window()  # Open orders window
        else:
            print("Checkout incomplete. Please fill all fields.")

    # Submit Button
    submit_button = tk.Button(checkout_window, text="Submit", font=("Arial", 12), bg="blue", fg="white", command=submit_order)
    submit_button.pack(pady=20)

# Main application window
def create_ecommerce_homepage():
    global root
    root = tk.Tk()
    root.title("Flipkart Clone")
    root.geometry("1200x800")
    root.resizable(True,True)

    

    # Create a Canvas and a Scrollbar
    canvas = tk.Canvas(root)
    scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas)

    scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    
    # Create a window in the canvas
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

    # Pack the canvas and scrollbar
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # Configure the canvas to use the scrollbar
    canvas.configure(yscrollcommand=scrollbar.set)

    # Colors and Fonts
    header_bg = "white"
    text_color = "black"
    button_color = "blue"
    main_bg = "white"

    # Fonts
    title_font = Font(family="Helvetica", size=36, weight="bold")
    text_font = Font(family="Arial", size=12)

    # Header Frame
    header_frame = tk.Frame(scrollable_frame, bg=header_bg)
    header_frame.pack(fill=tk.X)

    # 1) Flipkart Logo
    logo_image = Image.open("logo.png")
    logo_image = logo_image.resize((100, 50), Image.Resampling.LANCZOS)
    logo_photo = ImageTk.PhotoImage(logo_image)
    logo_label = tk.Label(header_frame, image=logo_photo, bg=header_bg)
    logo_label.image = logo_photo
    logo_label.pack(side=tk.LEFT, padx=20)

    # 2) Search Bar with icon (next to logo)
    search_frame = tk.Frame(header_frame, bg="lightblue")
    search_frame.pack(side=tk.LEFT, padx=20)

    search_icon_image = Image.open("search.png")
    search_icon_image = search_icon_image.resize((20, 20), Image.Resampling.LANCZOS)
    search_icon_photo = ImageTk.PhotoImage(search_icon_image)
    search_icon_label = tk.Label(search_frame, image=search_icon_photo, bg="lightblue")
    search_icon_label.image = search_icon_photo
    search_icon_label.pack(side=tk.LEFT, padx=5)

    search_entry = tk.Entry(search_frame, width=40, font=("Arial", 14), fg='grey', bg="lightblue",relief=tk.FLAT)
    search_entry.insert(0, 'Search for products, brands and more...')
    search_entry.bind('<FocusIn>', lambda event: on_entry_click(event, search_entry))
    search_entry.bind('<FocusOut>', lambda event: on_focusout(event, search_entry))
    search_entry.pack(side=tk.LEFT, padx=5)

    # 3) Login Section (icon + text)
    login_frame = tk.Frame(header_frame, bg=header_bg)
    login_frame.pack(side=tk.LEFT, padx=10)

    account_image = Image.open("myprofile.png")
    account_image = account_image.resize((30, 30), Image.Resampling.LANCZOS)
    account_photo = ImageTk.PhotoImage(account_image)

    account_button = tk.Button(login_frame, image=account_photo, bg=header_bg, relief=tk.FLAT)
    account_button.image = account_photo
    account_button.bind('<Enter>', show_login_menu)  # Show menu on hover
    account_button.bind('<Leave>', lambda e: None)  # Optional: Hide the menu if you need to on leave
    account_button.pack(side=tk.LEFT)

    login_label = tk.Label(login_frame, text="Login", font=("Arial", 12), bg=header_bg)
    login_label.pack(side=tk.LEFT, padx=5)

    # 4) Cart Section (icon + text)
    cart_frame = tk.Frame(header_frame, bg=header_bg)
    cart_frame.pack(side=tk.LEFT, padx=10)

    cart_image = Image.open("cart.png")
    cart_image = cart_image.resize((30, 30), Image.Resampling.LANCZOS)
    cart_photo = ImageTk.PhotoImage(cart_image)

    cart_button = tk.Button(cart_frame, image=cart_photo, bg=header_bg, relief=tk.FLAT,command=open_cart_window)
    cart_button.image = cart_photo
    cart_button.pack(side=tk.LEFT)

    cart_label = tk.Label(cart_frame, text="Cart", font=("Arial", 12), bg=header_bg)
    cart_label.pack(side=tk.LEFT, padx=5)

    # 5) Become a Seller Section (icon + text)
    seller_frame = tk.Frame(header_frame, bg=header_bg)
    seller_frame.pack(side=tk.LEFT, padx=10)

    seller_image = Image.open("seller.png")
    seller_image = seller_image.resize((30, 30), Image.Resampling.LANCZOS)
    seller_photo = ImageTk.PhotoImage(seller_image)

    seller_button = tk.Button(seller_frame, image=seller_photo, bg=header_bg, relief=tk.FLAT)
    seller_button.image = seller_photo
    seller_button.pack(side=tk.LEFT)

    seller_label = tk.Label(seller_frame, text="Become a Seller", font=("Arial", 12), bg=header_bg)
    seller_label.pack(side=tk.LEFT, padx=5)

    # 6) Three Dots Section (for notifications and customer care)
    three_dots_image = Image.open("dots.png")
    three_dots_image = three_dots_image.resize((30, 30), Image.Resampling.LANCZOS)
    three_dots_photo = ImageTk.PhotoImage(three_dots_image)

    three_dots_button = tk.Button(header_frame, image=three_dots_photo, bg=header_bg, relief=tk.FLAT)
    three_dots_button.image = three_dots_photo
    three_dots_button.bind('<Enter>', show_notification_menu)  # Show menu on hover
    three_dots_button.bind('<Leave>', lambda e: None)  # Optional: Hide the menu if you need to on leave
    three_dots_button.pack(side=tk.RIGHT, padx=10)

    
    # Categories Section
    categories_frame = tk.Frame(scrollable_frame, bg=main_bg)
    categories_frame.pack(pady=20)

    categories = [
        ("Grocery", "grocery.png"),
        ("Mobiles", "mobiles.png"),
        ("Fashion", "fashion.png"),
        ("Electronics", "electronics.png"),
        ("Home & Furnitures", "home.png"),
        ("Appliances", "appliances.png"),
        ("Flight Bookings", "flight.png"),
        ("Toys & More", "toys.png"),
        ("Two Wheelers", "two wheelers.png")
    ]

    # Using pack layout for categories in one line
    for category_name, category_icon in categories:
        category_frame = tk.Frame(categories_frame, bg=main_bg)
        category_frame.pack(side=tk.LEFT, padx=20, pady=10)  # Pack to the left for a horizontal layout

        # Load category icon
        icon_image = Image.open(category_icon)
        icon_image = icon_image.resize((60, 60), Image.Resampling.LANCZOS)  # Adjust size for better appearance
        icon_photo = ImageTk.PhotoImage(icon_image)

        icon_label = tk.Label(category_frame, image=icon_photo, bg=main_bg)
        icon_label.image = icon_photo  # Keep a reference to avoid garbage collection
        icon_label.pack()

        category_label = tk.Label(category_frame, text=category_name, font=text_font, bg=main_bg, fg=text_color)
        category_label.pack()

    # Image Slider
    slider = ImageSlider(scrollable_frame, ["banner2.png","banner2.png","banner3.png"]) 

    # Product Section
    create_product_section(scrollable_frame)

    # Footer Section
    footer_frame = tk.Frame(scrollable_frame, bg=header_bg)
    footer_frame.pack(fill=tk.X, pady=10)

    footer_label = tk.Label(footer_frame, text="© 2024 FlipKart Clone | Privacy Policy | Terms of Service", bg=header_bg, fg="black")
    footer_label.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    create_ecommerce_homepage()
