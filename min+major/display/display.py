import tkinter as tk

# Your Python script logic
a = "subhash"
b = "jgfdd"

# Create the main GUI window
root = tk.Tk()
root.title("Display Script Output")

# Label to display the value of 'a'
output_label_a = tk.Label(root, text=f"The value of 'a' is: {a}", font=("Arial", 14))
output_label_a.pack(pady=10)

# Label to display the value of 'b'
output_label_b = tk.Label(root, text=f"The value of 'b' is: {b}", font=("Arial", 14))
output_label_b.pack(pady=10)

# Run the GUI loop
root.mainloop()

