from tkinter import *


class MainWindow(Tk):
	def __init__(self, size=None):
		super().__init__()
		if size is None:
			size = {"weight": 200, "height": 300}

		self.size = size
		screen_weight, screen_height = self.wm_maxsize()
		self.geometry(f"{size["weight"]}x{size["height"]}"
		              f"+{(screen_weight - size["weight"]) // 2}"
		              f"+{(screen_height - size["height"]) // 2}")

		self.title("Выбор цвета")
		self.configure(bg='#4387A8')

		self.color = StringVar(value="Красный")
		self.hexcode = StringVar(value="#FF0000")

		Label(textvariable=self.hexcode,
		      justify='center',
		      width=size['weight'] // 15,
		      background='#4387A8').pack()

		Label(textvariable=self.color,
		                        justify='center',
		                        width=size['weight'] // 15,
		                        background='#4387A8').pack()

		buttons_data = [
			{"name": "Красный", "hex": "#FF0000"},
			{"name": "Оранжевый", "hex": "#FF7D00"},
			{"name": "Желтый", "hex": "#FFFF00"},
			{"name": "Зеленый", "hex": "#00FF00"},
			{"name": "Голубой", "hex": "#007dFF"},
			{"name": "Синий", "hex": "#0000FF"},
			{"name": "Фиолетовый", "hex": "#7F00FF"}
		]

		for button in buttons_data:
			Button(self, text="",
			       background=button['hex'],
			       width=10,
			       justify='center',
			       command=lambda i=button: self.change_color(i), ).pack()

	def change_color(self, i):
		self.color.set(value=i['name'])
		self.hexcode.set(value=i['hex'])


def main():
	window = MainWindow()
	window.mainloop()


if __name__ == "__main__":
	main()
