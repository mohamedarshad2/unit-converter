import tkinter as tk
from tkinter import ttk, messagebox


LENGTH_TO_METER = {
    "Millimeter (mm)": 0.001,
    "Centimeter (cm)": 0.01,
    "Meter (m)": 1.0,
    "Kilometer (km)": 1000.0,
    "Inch": 0.0254,
    "Foot": 0.3048,
    "Yard": 0.9144,
    "Mile": 1609.34,
}

WEIGHT_TO_KG = {
    "Gram (g)": 0.001,
    "Kilogram (kg)": 1.0,
    "Ounce": 0.0283495,
    "Pound": 0.453592,
    "Ton": 1000.0,
}

TEMPERATURE_UNITS = ["Celsius", "Fahrenheit", "Kelvin"]


class UnitConverterApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Unit Converter")
        self.root.geometry("500x360")
        self.root.resizable(False, False)

        self.category_var = tk.StringVar(value="Length")
        self.from_unit_var = tk.StringVar()
        self.to_unit_var = tk.StringVar()
        self.value_var = tk.StringVar()
        self.result_var = tk.StringVar(value="Result will appear here")

        self.create_widgets()
        self.update_units()

    def create_widgets(self) -> None:
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill="both", expand=True)

        title_label = ttk.Label(
            main_frame,
            text="Unit Converter",
            font=("Arial", 18, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        ttk.Label(main_frame, text="Category:").grid(row=1, column=0, sticky="w", pady=6)
        category_combo = ttk.Combobox(
            main_frame,
            textvariable=self.category_var,
            values=["Length", "Weight", "Temperature"],
            state="readonly",
            width=28
        )
        category_combo.grid(row=1, column=1, sticky="ew", pady=6)
        category_combo.bind("<<ComboboxSelected>>", lambda event: self.update_units())

        ttk.Label(main_frame, text="From Unit:").grid(row=2, column=0, sticky="w", pady=6)
        self.from_unit_combo = ttk.Combobox(
            main_frame,
            textvariable=self.from_unit_var,
            state="readonly",
            width=28
        )
        self.from_unit_combo.grid(row=2, column=1, sticky="ew", pady=6)

        ttk.Label(main_frame, text="To Unit:").grid(row=3, column=0, sticky="w", pady=6)
        self.to_unit_combo = ttk.Combobox(
            main_frame,
            textvariable=self.to_unit_var,
            state="readonly",
            width=28
        )
        self.to_unit_combo.grid(row=3, column=1, sticky="ew", pady=6)

        ttk.Label(main_frame, text="Value:").grid(row=4, column=0, sticky="w", pady=6)
        value_entry = ttk.Entry(main_frame, textvariable=self.value_var, width=30)
        value_entry.grid(row=4, column=1, sticky="ew", pady=6)

        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=20)

        convert_button = ttk.Button(button_frame, text="Convert", command=self.convert)
        convert_button.grid(row=0, column=0, padx=8)

        clear_button = ttk.Button(button_frame, text="Clear", command=self.clear_fields)
        clear_button.grid(row=0, column=1, padx=8)

        result_title = ttk.Label(main_frame, text="Converted Result:", font=("Arial", 11, "bold"))
        result_title.grid(row=6, column=0, columnspan=2, pady=(10, 5))

        result_label = ttk.Label(
            main_frame,
            textvariable=self.result_var,
            font=("Arial", 12),
            relief="solid",
            anchor="center",
            padding=12
        )
        result_label.grid(row=7, column=0, columnspan=2, sticky="ew", pady=6)

        main_frame.columnconfigure(1, weight=1)

    def update_units(self) -> None:
        category = self.category_var.get()

        if category == "Length":
            units = list(LENGTH_TO_METER.keys())
        elif category == "Weight":
            units = list(WEIGHT_TO_KG.keys())
        else:
            units = TEMPERATURE_UNITS

        self.from_unit_combo["values"] = units
        self.to_unit_combo["values"] = units

        if units:
            self.from_unit_var.set(units[0])
            self.to_unit_var.set(units[1] if len(units) > 1 else units[0])

    def convert(self) -> None:
        try:
            value = float(self.value_var.get().strip())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid numeric value.")
            return

        from_unit = self.from_unit_var.get()
        to_unit = self.to_unit_var.get()
        category = self.category_var.get()

        if not from_unit or not to_unit:
            messagebox.showerror("Missing Unit", "Please select both units.")
            return

        if category == "Length":
            result = self.convert_standard(value, from_unit, to_unit, LENGTH_TO_METER)
        elif category == "Weight":
            result = self.convert_standard(value, from_unit, to_unit, WEIGHT_TO_KG)
        else:
            result = self.convert_temperature(value, from_unit, to_unit)

        self.result_var.set(f"{value} {from_unit} = {result:.4f} {to_unit}")

    @staticmethod
    def convert_standard(value: float, from_unit: str, to_unit: str, conversion_map: dict) -> float:
        base_value = value * conversion_map[from_unit]
        return base_value / conversion_map[to_unit]

    @staticmethod
    def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
        if from_unit == to_unit:
            return value

        if from_unit == "Celsius":
            celsius = value
        elif from_unit == "Fahrenheit":
            celsius = (value - 32) * 5 / 9
        else:  # Kelvin
            celsius = value - 273.15

        if to_unit == "Celsius":
            return celsius
        elif to_unit == "Fahrenheit":
            return (celsius * 9 / 5) + 32
        else:  # Kelvin
            return celsius + 273.15

    def clear_fields(self) -> None:
        self.value_var.set("")
        self.result_var.set("Result will appear here")
        self.update_units()


def main() -> None:
    root = tk.Tk()
    app = UnitConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()