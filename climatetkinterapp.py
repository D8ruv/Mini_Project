import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression


df = None
country_df = None

# --------------------------------------
# Load CSV
# --------------------------------------
def load_csv():
    global df

    file_path = filedialog.askopenfilename(
        title="Select Climate CSV",
        filetypes=[("CSV Files", "*.csv")]
    )

    if not file_path:
        return

    try:
        df = pd.read_csv(file_path)

        # Fill country selection
        countries = sorted(df["country"].unique())
        country_menu['values'] = countries

        messagebox.showinfo("Loaded", "CSV loaded successfully! Select a country.")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# --------------------------------------
# Load selected country
# --------------------------------------
def load_country():
    global country_df

    if df is None:
        messagebox.showerror("Error", "Load CSV first!")
        return

    country = country_var.get()

    if country == "":
        messagebox.showerror("Error", "Select a country!")
        return

    country_df = df[df["country"] == country]

    text_box.delete("1.0", tk.END)
    text_box.insert(tk.END, country_df.to_string(index=False))


# --------------------------------------
# Show plot
# --------------------------------------
def show_plot():
    if country_df is None:
        messagebox.showerror("Error", "Select a country first!")
        return

    variable = variable_var.get()
    plt.plot(country_df['year'], country_df[variable], marker='o')
    plt.xlabel("Year")
    plt.ylabel(variable.replace("_", " ").title())
    plt.title(f"{variable.replace('_', ' ').title()} Trend in {country_var.get()}")
    plt.grid(True)
    plt.show()


# --------------------------------------
# Predict next year value
# --------------------------------------
def predict_next_year():
    if country_df is None:
        messagebox.showerror("Error", "Select a country first!")
        return

    variable = variable_var.get()
    next_year = country_df['year'].max() + 1

    X = country_df[['year']]
    y = country_df[variable]

    model = LinearRegression()
    model.fit(X, y)

    prediction = model.predict([[next_year]])[0]

    messagebox.showinfo(
        "Prediction",
        f"Predicted {variable.replace('_',' ').title()} for {next_year}:\n\n{prediction:.2f}"
    )


# --------------------------------------
# GUI
# --------------------------------------
root = tk.Tk()
root.title("Climate Data App")
root.geometry("1000x750")


# Load CSV Button
tk.Button(root, text="Load Climate CSV", command=load_csv).pack(pady=10)


# Country Dropdown
tk.Label(root, text="Select Country:").pack()
country_var = tk.StringVar()
country_menu = ttk.Combobox(root, textvariable=country_var, width=30)
country_menu.pack(pady=5)

tk.Button(root, text="Load Country Data", command=load_country).pack(pady=10)

#style app
style = ttk.Style()
style.theme_use('clam')
style.configure('TButton', font=('Helvetica', 12), padding=6, foreground='blue', background='teal')
style.configure('TLabel', font=('Helvetica', 12))
style.configure('TCombobox', font=('Helvetica', 12), padding=5)

# Variable Dropdown
tk.Label(root, text="Select Climate Variable:").pack()
variable_var = tk.StringVar()
variable_menu = ttk.Combobox(
    root,
    textvariable=variable_var,
    values=["temperature", "humidity", "wind_speed", "precipitation"],
    width=30
)
variable_menu.current(0)
variable_menu.pack(pady=5)


# Buttons for plot & prediction
tk.Button(root, text="Plot Variable", command=show_plot).pack(pady=10)
tk.Button(root, text="Predict Next Year", command=predict_next_year).pack(pady=10)


# Text Box
text_box = tk.Text(root, width=80, height=15)
text_box.pack(pady=10)


root.mainloop()
