import tkinter as tk

font = ('Times New Roman', 16)
gray = '#b1b2b1'
orange = '#eacda1'
padx = 2
pady = 2

root = tk.Tk()
root.geometry("315x315+200+200")
root.title("Calculator")
root.attributes("-alpha", 1)
root["background"] = "#ffffff"

result_num = tk.StringVar()
result_num.set('')

# 显示结果的标签
tk.Label(
    root,
    textvariable=result_num,
    font=font,
    height=2,
    width=24,
    justify=tk.LEFT,
    anchor=tk.SE,
).grid(row=1, column=1, columnspan=4,)

# 第一行按钮
button_clear = tk.Button(root, text='C', width=5, font=font, relief=tk.FLAT, bg=gray,)
button_back = tk.Button(root, text='<-', width=5, font=font, relief=tk.FLAT, bg=gray,)
button_division = tk.Button(root, text='/', width=5, font=font, relief=tk.FLAT, bg=gray,)
button_multiplication = tk.Button(root, text='x', width=5, font=font, relief=tk.FLAT, bg=gray,)
button_clear.grid(row=2, column=1, padx=padx, pady=2)
button_back.grid(row=2, column=2, padx=padx, pady=2)
button_division.grid(row=2, column=3, padx=padx, pady=2)
button_multiplication.grid(row=2, column=4, padx=padx, pady=2)

# 第二行按钮
button_7 = tk.Button(root, text='7', width=5, font=font, relief=tk.FLAT, bg=orange,)
button_8 = tk.Button(root, text='8', width=5, font=font, relief=tk.FLAT, bg=orange,)
button_9 = tk.Button(root, text='9', width=5, font=font, relief=tk.FLAT, bg=orange,)
button_subtraction = tk.Button(root, text='-', width=5, font=font, relief=tk.FLAT, bg=gray,)
button_7.grid(row=3, column=1, padx=padx, pady=2)
button_8.grid(row=3, column=2, padx=padx, pady=2)
button_9.grid(row=3, column=3, padx=padx, pady=2)
button_subtraction.grid(row=3, column=4, padx=padx, pady=2)

# 第三行按钮
button_4 = tk.Button(root, text='4', width=5, font=font, relief=tk.FLAT, bg=orange,)
button_5 = tk.Button(root, text='5', width=5, font=font, relief=tk.FLAT, bg=orange,)
button_6 = tk.Button(root, text='6', width=5, font=font, relief=tk.FLAT, bg=orange,)
button_addition = tk.Button(root, text='+', width=5, font=font, relief=tk.FLAT, bg=gray,)
button_4.grid(row=4, column=1, padx=padx, pady=2)
button_5.grid(row=4, column=2, padx=padx, pady=2)
button_6.grid(row=4, column=3, padx=padx, pady=2)
button_addition.grid(row=4, column=4, padx=padx, pady=2)

# 第四行按钮
button_1 = tk.Button(root, text='1', width=5, font=font, relief=tk.FLAT, bg=orange,)
button_2 = tk.Button(root, text='2', width=5, font=font, relief=tk.FLAT, bg=orange,)
button_3 = tk.Button(root, text='3', width=5, font=font, relief=tk.FLAT, bg=orange,)
button_1.grid(row=5, column=1, padx=padx, pady=2)
button_2.grid(row=5, column=2, padx=padx, pady=2)
button_3.grid(row=5, column=3, padx=padx, pady=2)

# 第五行按钮
button_0 = tk.Button(root, text='0', width=11, font=font, relief=tk.FLAT, bg=orange,)
button_0.grid(row=6, column=1, padx=padx, pady=2, columnspan=2)

button_equal = tk.Button(root, text='=', width=5, height=3, font=font, relief=tk.FLAT, bg=gray,)
button_equal.grid(row=5, column=4, padx=padx, pady=2, rowspan=2)

button_dot = tk.Button(root, text='.', width=5, font=font, relief=tk.FLAT, bg=orange,)
button_dot.grid(row=6, column=3, padx=padx, pady=2)

# 按钮点击事件：添加数字或运算符
def click_buttom(num):
    print('number:\t', num)
    result_num.set(result_num.get() + num)

# 计算结果（删除多余的 num 参数）
def calculation():
    try:
        num_input = result_num.get()
        num_input = num_input.replace('x', '*')  # 将 x 替换为 * 以支持乘法
        print(num_input)  # 打印输入的表达式，方便调试
        result = eval(num_input)
        # 处理整数显示（如 3.0 显示为 3）
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        result_num.set(str(result))
    except Exception as e:
        # 处理错误输入（如连续运算符、空表达式等）
        result_num.set("Error")

# 绑定数字和运算符按钮
button_0.config(command=lambda: click_buttom('0'))
button_1.config(command=lambda: click_buttom('1'))
button_2.config(command=lambda: click_buttom('2'))
button_3.config(command=lambda: click_buttom('3'))
button_4.config(command=lambda: click_buttom('4'))
button_5.config(command=lambda: click_buttom('5'))
button_6.config(command=lambda: click_buttom('6'))
button_7.config(command=lambda: click_buttom('7'))
button_8.config(command=lambda: click_buttom('8'))
button_9.config(command=lambda: click_buttom('9'))
button_addition.config(command=lambda: click_buttom('+'))
button_subtraction.config(command=lambda: click_buttom('-'))
button_multiplication.config(command=lambda: click_buttom('x'))  # 注意这里用 x 显示，后续会替换为 *
button_division.config(command=lambda: click_buttom('/'))
button_dot.config(command=lambda: click_buttom('.'))

# 绑定清除和回退按钮（补充功能）
def clear_all():
    result_num.set('')

def backspace():
    current = result_num.get()
    if current:
        result_num.set(current[:-1])

button_clear.config(command=clear_all)
button_back.config(command=backspace)

# 绑定等号按钮
button_equal.config(command=calculation)

root.mainloop()