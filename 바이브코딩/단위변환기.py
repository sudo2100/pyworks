import tkinter as tk
from tkinter import ttk, messagebox

class UnitConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("단위 변환기")
        self.root.geometry("600x700")
        
        # 제목
        title_label = tk.Label(root, text="단위 변환기", 
                               font=("Arial", 18, "bold"), fg="darkblue")
        title_label.pack(pady=15)
        
        # 변환 종류 선택
        category_frame = tk.LabelFrame(root, text="변환 종류 선택", font=("Arial", 12, "bold"))
        category_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(category_frame, text="변환할 단위:", font=("Arial", 11)).pack(side=tk.LEFT, padx=10, pady=10)
        
        self.category_var = tk.StringVar(value="길이")
        self.category_combo = ttk.Combobox(category_frame, textvariable=self.category_var, 
                                           values=["길이", "무게", "온도", "부피"], 
                                           font=("Arial", 11), state="readonly", width=15)
        self.category_combo.pack(side=tk.LEFT, padx=5, pady=10)
        self.category_combo.bind("<<ComboboxSelected>>", self.update_units)
        
        # 입력 프레임
        input_frame = tk.LabelFrame(root, text="변환 입력", font=("Arial", 12, "bold"))
        input_frame.pack(pady=10, padx=20, fill=tk.X)
        
        # 첫 번째 행 - 입력값과 단위
        input_row1 = tk.Frame(input_frame)
        input_row1.pack(fill=tk.X, padx=10, pady=10)
        
        # 입력값
        tk.Label(input_row1, text="입력값:", font=("Arial", 11, "bold")).pack(side=tk.LEFT, padx=5)
        
        self.input_entry = tk.Entry(input_row1, font=("Arial", 12), width=12)
        self.input_entry.pack(side=tk.LEFT, padx=5)
        self.input_entry.bind('<Return>', lambda e: self.convert())
        
        # 출발 단위
        tk.Label(input_row1, text="에서:", font=("Arial", 11, "bold")).pack(side=tk.LEFT, padx=5)
        
        self.from_unit_var = tk.StringVar(value="m")
        self.from_unit_combo = ttk.Combobox(input_row1, textvariable=self.from_unit_var,
                                            font=("Arial", 11), state="readonly", width=12)
        self.from_unit_combo.pack(side=tk.LEFT, padx=5)
        
        # 목표 단위
        tk.Label(input_row1, text="으로:", font=("Arial", 11, "bold")).pack(side=tk.LEFT, padx=5)
        
        self.to_unit_var = tk.StringVar(value="cm")
        self.to_unit_combo = ttk.Combobox(input_row1, textvariable=self.to_unit_var,
                                          font=("Arial", 11), state="readonly", width=12)
        self.to_unit_combo.pack(side=tk.LEFT, padx=5)
        
        # 두 번째 행 - 변환 버튼
        input_row2 = tk.Frame(input_frame)
        input_row2.pack(fill=tk.X, padx=10, pady=10)
        
        btn_convert = tk.Button(input_row2, text="변환", command=self.convert,
                               font=("Arial", 14, "bold"), bg="lightblue", 
                               width=50, height=2, relief=tk.RAISED)
        btn_convert.pack(fill=tk.X, padx=5, pady=5)
        
        # 결과 표시
        result_frame = tk.LabelFrame(root, text="변환 결과", font=("Arial", 12, "bold"))
        result_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        tk.Label(result_frame, text="결과:", font=("Arial", 11, "bold")).pack(anchor=tk.W, padx=10, pady=(10, 5))
        
        self.result_text = tk.Text(result_frame, height=10, font=("Courier", 12), 
                                   bg="lightyellow", relief=tk.SUNKEN)
        self.result_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # 버튼 프레임
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)
        
        btn_clear = tk.Button(button_frame, text="초기화", command=self.clear,
                             font=("Arial", 11), bg="lightcoral", width=15)
        btn_clear.pack(side=tk.LEFT, padx=5)
        
        btn_swap = tk.Button(button_frame, text="단위 교환", command=self.swap_units,
                            font=("Arial", 11), bg="lightgreen", width=15)
        btn_swap.pack(side=tk.LEFT, padx=5)
        
        # 단위 정보
        self.length_units = ["m (미터)", "cm (센티미터)", "mm (밀리미터)", "km (킬로미터)", 
                            "inch (인치)", "foot (피트)", "yard (야드)", "mile (마일)"]
        self.weight_units = ["kg (킬로그램)", "g (그램)", "mg (밀리그램)", "ton (톤)",
                            "lb (파운드)", "oz (온스)"]
        self.temp_units = ["°C (섭씨)", "°F (화씨)", "K (켈빈)"]
        self.volume_units = ["L (리터)", "ml (밀리리터)", "gallon (갤런)", "pint (파인트)"]
        
        self.update_units()
    
    def update_units(self, event=None):
        """변환 종류에 따라 단위 업데이트"""
        category = self.category_var.get()
        
        if category == "길이":
            units = self.length_units
        elif category == "무게":
            units = self.weight_units
        elif category == "온도":
            units = self.temp_units
        else:  # 부피
            units = self.volume_units
        
        self.from_unit_combo['values'] = units
        self.to_unit_combo['values'] = units
        
        self.from_unit_combo.current(0)
        self.to_unit_combo.current(1)
        
        self.clear()
    
    def convert(self):
        """단위 변환 실행"""
        try:
            value = float(self.input_entry.get())
        except ValueError:
            messagebox.showerror("오류", "숫자를 입력하세요!")
            return
        
        category = self.category_var.get()
        from_unit = self.from_unit_combo.get()
        to_unit = self.to_unit_combo.get()
        
        result = self.calculate_conversion(value, category, from_unit, to_unit)
        
        if result is not None:
            display = f"{value} {from_unit}\n= {result:.6g} {to_unit}"
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, display)
        else:
            messagebox.showerror("오류", "변환할 수 없습니다!")
    
    def calculate_conversion(self, value, category, from_unit, to_unit):
        """변환 계산"""
        from_base = self.to_base(value, category, from_unit)
        
        if from_base is None:
            return None
        
        return self.from_base(from_base, category, to_unit)
    
    def to_base(self, value, category, unit):
        """단위를 기본 단위로 변환"""
        if category == "길이":
            units = {
                "m (미터)": 1,
                "cm (센티미터)": 0.01,
                "mm (밀리미터)": 0.001,
                "km (킬로미터)": 1000,
                "inch (인치)": 0.0254,
                "foot (피트)": 0.3048,
                "yard (야드)": 0.9144,
                "mile (마일)": 1609.34
            }
        elif category == "무게":
            units = {
                "kg (킬로그램)": 1,
                "g (그램)": 0.001,
                "mg (밀리그램)": 0.000001,
                "ton (톤)": 1000,
                "lb (파운드)": 0.453592,
                "oz (온스)": 0.0283495
            }
        elif category == "온도":
            return value  # 온도는 특별히 처리
        elif category == "부피":
            units = {
                "L (리터)": 1,
                "ml (밀리리터)": 0.001,
                "gallon (갤런)": 3.78541,
                "pint (파인트)": 0.473176
            }
        
        return value * units.get(unit, 1) if unit in units else None
    
    def from_base(self, value, category, unit):
        """기본 단위에서 목표 단위로 변환"""
        if category == "길이":
            units = {
                "m (미터)": 1,
                "cm (센티미터)": 100,
                "mm (밀리미터)": 1000,
                "km (킬로미터)": 0.001,
                "inch (인치)": 39.3701,
                "foot (피트)": 3.28084,
                "yard (야드)": 1.09361,
                "mile (마일)": 0.000621371
            }
        elif category == "무게":
            units = {
                "kg (킬로그램)": 1,
                "g (그램)": 1000,
                "mg (밀리그램)": 1000000,
                "ton (톤)": 0.001,
                "lb (파운드)": 2.20462,
                "oz (온스)": 35.274
            }
        elif category == "온도":
            # 온도 변환은 직접 처리
            from_unit = self.from_unit_combo.get()
            to_unit = self.to_unit_combo.get()
            
            if from_unit == "°C (섭씨)":
                celsius = value
            elif from_unit == "°F (화씨)":
                celsius = (value - 32) * 5/9
            else:  # 켈빈
                celsius = value - 273.15
            
            if to_unit == "°C (섭씨)":
                return celsius
            elif to_unit == "°F (화씨)":
                return celsius * 9/5 + 32
            else:  # 켈빈
                return celsius + 273.15
        
        elif category == "부피":
            units = {
                "L (리터)": 1,
                "ml (밀리리터)": 1000,
                "gallon (갤런)": 0.264172,
                "pint (파인트)": 2.11338
            }
        
        return value * units.get(unit, 1) if unit in units else None
    
    def clear(self):
        """초기화"""
        self.input_entry.delete(0, tk.END)
        self.result_text.delete(1.0, tk.END)
    
    def swap_units(self):
        """출발 단위와 목표 단위 교환"""
        from_unit = self.from_unit_var.get()
        to_unit = self.to_unit_var.get()
        
        self.from_unit_var.set(to_unit)
        self.to_unit_var.set(from_unit)
        
        self.clear()

# 실행
if __name__ == "__main__":
    root = tk.Tk()
    app = UnitConverterApp(root)
    root.mainloop()
