import tkinter as tk

# Function to display a single variable's value
def show_value(value):
    # Create a standalone pop-up window
    value_window = tk.Tk()  # Use Tk directly since there's no main root window
    value_window.title("Value Display")
    label = tk.Label(value_window, text=f"The value is: {value}", font=("Arial", 14))
    label.pack(pady=20, padx=20)
    # Close the window after 5 seconds
    value_window.after(5000, value_window.destroy)
    # Run the GUI loop for this window
    value_window.mainloop()

# Example usage
a = "subhash"
b= a + " good boy"
show_value(b)


