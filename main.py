import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import tkinter as tk


def text_to_images(text: str):
    img_list = []
    words = text.split()
    for word_num in range(len(words)):
        # 1. Создаем белое изображение (размер 800x600, цвет фона белый 'white')
        width, height = 800, 150
        image = Image.new("RGB", (width, height), "white")

        # 2. Настраиваем шрифт и текст
        # В Windows системные шрифты обычно лежат в C:\Windows\Fonts\, на Linux - /usr/share/fonts/
        font = ImageFont.truetype("DejaVuSansMono.ttf", 36)

        word = words[word_num]
        text_color = (0, 0, 0)  # Цвет текста — черный

        # 3. Рисуем текст на изображении
        draw = ImageDraw.Draw(image)
        draw.text((75, 50), word, fill=text_color, font=font)

        # 4. Сохраняем результат
        img_list.append(image)

    # Дополнительно создаём белую картинку для последнего кадра
    width, height = 800, 150
    image = Image.new("RGB", (width, height), "white")
    img_list.append(image)

    return img_list


def images_to_video(image_list, video_name, fps):
    images_num = len(image_list)

    # Читаем первую картинку, чтобы узнать ее размер
    frame = cv2.cvtColor(np.array(image_list[0]), cv2.COLOR_RGB2BGR)
    height, width, layers = frame.shape

    # Создаем объект VideoWriter (для mp4 используется кодек 'mp4v')
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    video = cv2.VideoWriter(video_name, fourcc, fps, (width, height))

    # Перебираем все изображения и добавляем их в видеоряд
    for img_num in range(images_num):
        frame = cv2.cvtColor(np.array(image_list[img_num]), cv2.COLOR_RGB2BGR)
        for i in range(fps):
            video.write(frame)

    # Освобождаем память
    cv2.destroyAllWindows()
    video.release()


def make_video_from_text():
    label_finish.config(text='Унижаем голосолюба...')
    text = text_area.get(1.0, tk.END)
    FPS = 6  # Количество кадров в секунду
    img_list = text_to_images(text)
    images_to_video(img_list, 'Наказание.mp4', FPS)
    label_finish.config(text='Видео создано. Файл \'Наказание.mp4\'')





root = tk.Tk()
root.title("Накажи голосолюба")
root.geometry("400x250")
root.resizable(True, True)

label = tk.Label(root, text='Введите текст: ')
label.grid(row=0, column=0)

text_area = tk.Text(root, height=10, width=40)
text_area.grid(row=1, column=0)

btn = tk.Button(root, text='Собрать наказание', command=make_video_from_text)
btn.grid(row=2, column=0)

label_finish = tk.Label(root, text='')
label_finish.grid(row=3, column=0)

root.mainloop()