import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
import os
import json

script_dir = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(script_dir, "param.json")

with open(json_path, "r") as f:
    component_data = json.load(f)

#default params
def load_param_file(filename):
    params = {}
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            key, value = line.split(",")

            try:
                value = float(value)
            except:
                pass

            params[key] = value

    return params

default_params = load_param_file("default_params.param")

#component functions
def optical_flow(enable_params, config_params):
    enable = component_data["optical_flow"][0]["enable"]
    config = component_data["optical_flow"][0]["config"]

    for key, value in enable.items():
        enable_params[key] = value

    for key, value in config.items():
        config_params[key] = value

    return enable_params, config_params

def gps(enable_params, config_params):
    enable = component_data["gps"][0]["enable"]
    config = component_data["gps"][0]["config"]

    for key, value in enable.items():
        enable_params[key] = value

    for key, value in config.items():
        config_params[key] = value

    return enable_params, config_params

def esc4in1(enable_params, config_params):
    enable = component_data["esc4in1"][0]["enable"]
    config = component_data["esc4in1"][0]["config"]

    for key, value in enable.items():
        enable_params[key] = value

    for key, value in config.items():
        config_params[key] = value
    
    return enable_params, config_params

def esc1in1(enable_params, config_params):
    enable = component_data["esc1in1"][0]["enable"]
    config = component_data["esc1in1"][0]["config"]

    for key, value in enable.items():
        enable_params[key] = value

    for key, value in config.items():
        config_params[key] = value
    
    return enable_params, config_params

#function dict
component_functions = {
    "GPS":gps,
    "OPF":optical_flow,
    "ESC4IN1":esc4in1,
    "ESC1IN1":esc1in1
}

#func generate file
def generate_param_folder(enable_params, config_params, folder_name="parameter_generated"):

    documents_path = os.path.join(os.path.expanduser("~"), "Documents")
    folder_path = os.path.join(documents_path, folder_name)

    os.makedirs(folder_path, exist_ok=True)

    enable_file = os.path.join(folder_path, "enable.param")
    config_file = os.path.join(folder_path, "config.param")

    with open(enable_file, "w") as f:
        for key, value in enable_params.items():
            f.write(f"{key},{value}\n")

    with open(config_file, "w") as f:
        for key, value in config_params.items():
            f.write(f"{key},{value}\n")

    return folder_path

#func GUI
selected_components = []

def set_default():
    global default_params

    filepath = filedialog.askopenfilename(
        title="Select param file",
        filetypes=[("Param files", "*.param"), ("All files", "*.*")]
    )

    if filepath:
        default_params = load_param_file(filepath)
    

def add_component():
    comp = component_var.get()
    
    if comp:
        selected_components.append(comp)
        listbox.insert(tk.END, comp)

def remove_component():
    comp = component_var.get()

    if comp:
        selected_components.pop()
        listbox.delete(tk.END)

def generate_config():

    enable_params = {}
    config_params = default_params.copy()

    for comp in selected_components:
        func = component_functions[comp]
        enable_params, config_params = func(enable_params, config_params)

    generate_param_folder(enable_params, config_params)

    status_label.config(text="Param folder generated!")

#GUI (Anjay)
root = tk.Tk()
root.title("Drone Parameter Generator")
root.geometry("550x350")


# Dropdown for components
component_var = tk.StringVar()

dropdown = ttk.Combobox(
    root,
    textvariable=component_var,
    values=list(component_functions.keys())
)

dropdown.pack(pady=10)

# Set button
set_default_button = tk.Button(root, text="Set Default Parameter File", command=set_default)
set_default_button.pack(pady=10)

# Add and Remove button
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_button = tk.Button(button_frame, text="Add Component", command=add_component)
remove_button = tk.Button(button_frame, text="Remove Component", command=remove_component)

add_button.grid(row=0, column=0, padx=5)
remove_button.grid(row=0, column=1, padx=5)

# Selected component list
listbox = tk.Listbox(root, height=8)
listbox.pack(pady=10)

# Generate button
generate_button = tk.Button(root, text="Confirm / Generate Params", command=generate_config)
generate_button.pack(pady=10)

# Status label
status_label = tk.Label(root, text="")
status_label.pack()

root.mainloop()