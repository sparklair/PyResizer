from PIL import Image
import os
import sys

OUTPUT_DIR = "output"

def resize_image(input_path: str, width: int, height: int):
    # Создаём папку output, если её нет
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Загружаем изображение
    img = Image.open(input_path)

    # Растягиваем под нужный размер
    resized = img.resize((width, height), Image.LANCZOS)

    # Имя файла и расширение сохраняются
    filename = os.path.basename(input_path)
    output_path = os.path.join(OUTPUT_DIR, filename)

    # Сохраняем в исходном формате
    resized.save(output_path, format=img.format)

    print(f"Готово: {output_path} ({width}x{height})")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Использование:")
        print("python resize_image.py IMAGE_PATH WIDTH HEIGHT")
        sys.exit(1)

    _, image_path, w, h = sys.argv
    resize_image(image_path, int(w), int(h))
