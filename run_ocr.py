from paddleocr import PaddleOCR
# 不带任何多余入参，自动适配CPU
ocr = PaddleOCR()
img_path = "./images/测试图.jpg"
result = ocr.ocr(img_path)

for res in result[0]:
    txt, score = res[1]
    print("识别文字：", txt, "置信：", score)
