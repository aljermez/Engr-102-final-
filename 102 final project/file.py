import random
import tkinter as tk
from tkinter import ttk

# estimate power


def estimate_power_MW(steam_temp_C,
                      steam_pressure_MPa,
                      mass_flow_kg_s,
                      turbine_eff,
                      generator_eff):
    """
    Very simplified teaching model for power output from steam.
    NOT real thermodynamics – just consistent numbers for ENGR 102.
    """

    # Fake "enthalpy" model that scales with temperature
    h_kJ_per_kg = 2600.0 + 5.0 * (steam_temp_C - 280.0)

    # Thermal power in kW (kJ/s = kW)
    thermal_power_kW = mass_flow_kg_s * h_kJ_per_kg

    # Electrical power in MW
    electrical_power_kW = thermal_power_kW * turbine_eff * generator_eff
    electrical_power_MW = electrical_power_kW / 1000.0

    return electrical_power_MW



# Dataset generation


def generate_dataset(num_days, interval_min):
    """
    Generate a list of rows over num_days with time step interval_min.
    Each row is a dict with:
        day, time_str, T_C, P_MPa, m_dot, eta_turb, eta_gen, P_MW
    """
    rows = []

    total_minutes = num_days * 24 * 60
    current_minute = 0

   
    steam_temp_C = random.randint(270, 290)
    steam_pressure_MPa = round(random.uniform(4.5, 6.0), 2)
    mass_flow_kg_s = random.randint(500, 650)

    while current_minute < total_minutes:
        day = current_minute // (24 * 60) + 1
        minute_in_day = current_minute % (24 * 60)
        hour = minute_in_day // 60
        minute = minute_in_day % 60
        time_str = f"{hour:02d}:{minute:02d}"

        # Small random changes to keep values smooth and realistic
        steam_temp_C += random.randint(-2, 2)
        steam_temp_C = max(260, min(320, steam_temp_C))

        steam_pressure_MPa += random.uniform(-0.1, 0.1)
        steam_pressure_MPa = round(max(4.0, min(7.0, steam_pressure_MPa)), 2)

        mass_flow_kg_s += random.randint(-10, 10)
        mass_flow_kg_s = max(400, min(800, mass_flow_kg_s))

        turbine_eff = round(random.uniform(0.30, 0.40), 2)
        generator_eff = 0.95

        power_MW = estimate_power_MW(
            steam_temp_C,
            steam_pressure_MPa,
            mass_flow_kg_s,
            turbine_eff,
            generator_eff
        )

        row = {
            "day": day,
            "time": time_str,
            "T_C": steam_temp_C,
            "P_MPa": steam_pressure_MPa,
            "m_dot": mass_flow_kg_s,
            "eta_turb": turbine_eff,
            "eta_gen": generator_eff,
            "P_MW": power_MW
        }
        rows.append(row)

        current_minute += interval_min

    return rows



# GUI callback


def generate_and_display():
    """Generate dataset based on GUI inputs and show in the text box."""
    try:
        num_days = int(num_days_var.get())
        interval_min = int(interval_var.get())
        if num_days <= 0 or interval_min <= 0:
            raise ValueError
    except ValueError:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, "Please enter positive integers for days and interval.\n")
        return

    rows = generate_dataset(num_days, interval_min)

    output_text.delete("1.0", tk.END)
    header = (
        "Day | Time  | Temp (C) | Pressure (MPa) | Flow (kg/s) "
        "| Turbine η | Gen η | Power (MW)\n"
    )
    output_text.insert(tk.END, header)
    output_text.insert(tk.END, "-" * len(header) + "\n")

    for r in rows:
        line = (
            f"{r['day']:3d} | "
            f"{r['time']:5s} | "
            f"{r['T_C']:8d} | "
            f"{r['P_MPa']:13.2f} | "
            f"{r['m_dot']:11d} | "
            f"{r['eta_turb']:9.2f} | "
            f"{r['eta_gen']:5.2f} | "
            f"{r['P_MW']:9.2f}\n"
        )
        output_text.insert(tk.END, line)



# Build the GUI


root = tk.Tk()
root.title("PWR Power Dataset Generator")

# Top frame with inputs
controls_frame = ttk.Frame(root, padding=10)
controls_frame.pack(fill="x")

ttk.Label(controls_frame, text="Number of days:").grid(row=0, column=0, sticky="w")
num_days_var = tk.StringVar(value="3")
num_days_entry = ttk.Entry(controls_frame, textvariable=num_days_var, width=5)
num_days_entry.grid(row=0, column=1, padx=(5, 15))

ttk.Label(controls_frame, text="Interval (minutes):").grid(row=0, column=2, sticky="w")
interval_var = tk.StringVar(value="15")
interval_entry = ttk.Entry(controls_frame, textvariable=interval_var, width=5)
interval_entry.grid(row=0, column=3, padx=(5, 15))

generate_button = ttk.Button(controls_frame, text="Generate Dataset", command=generate_and_display)
generate_button.grid(row=0, column=4)

# Text output area
output_frame = ttk.Frame(root, padding=10)
output_frame.pack(fill="both", expand=True)

output_text = tk.Text(output_frame, width=110, height=30)
output_text.pack(fill="both", expand=True)

root.mainloop()