from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

OUT = Path(__file__).with_name('yandex-direct-report-mockup.png')
W, H = 1200, 1420
im = Image.new('RGB', (W, H), '#17212b')
d = ImageDraw.Draw(im)
reg = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
bold = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
mono = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
F = lambda path, size: ImageFont.truetype(path, size)

def text(x, y, value, size=27, color='#17212b', weight='regular', spacing=7):
    font = F(bold if weight == 'bold' else reg, size)
    d.multiline_text((x, y), value, font=font, fill=color, spacing=spacing)

def bubble(y, h):
    d.rounded_rectangle((180, y, 1135, y+h), radius=28, fill='#e8f7df')

# Header
d.ellipse((55, 45, 125, 115), fill='#f4b400')
text(74, 61, 'D', 32, '#ffffff', 'bold')
text(145, 48, 'Yandex.Direct · SkyPay', 34, '#ffffff', 'bold')
text(145, 89, 'Закрытый Telegram-топик команды', 22, '#9fb0c0')

bubble(150, 250)
text(215, 182, 'Еженедельный отчёт по рекламе', 31, '#17212b', 'bold')
text(215, 230, 'Период: 3–9 августа 2026', 24)
text(215, 268, 'Сравнение: 27 июля – 2 августа', 24)
d.rounded_rectangle((215, 315, 390, 352), radius=16, fill='#ddecff')
text(234, 320, 'ДЕМО-ДАННЫЕ', 19, '#175cd3', 'bold')
text(215, 365, 'Расход снизился вместе с трафиком.\nCPA вырос в двух кампаниях.', 23)

bubble(425, 470)
text(215, 455, 'Основные KPI', 29, '#17212b', 'bold')
# KPI panel
d.rounded_rectangle((215, 510, 1100, 760), radius=18, fill='#ffffff', outline='#cdd9c6', width=2)
rows = [
    ('Показатель', 'Значение', 'Δ'),
    ('Показы', '245 800', '−12,4%'),
    ('Клики', '6 420', '−8,7%'),
    ('CTR', '2,61%', '+0,11 п.п.'),
    ('Расход', '318 500 ₽', '−6,2%'),
    ('Конверсии', '284', '−15,7%'),
    ('CPA', '1 121 ₽', '+11,3%'),
]
font = F(mono, 23)
for i, (a,b,c) in enumerate(rows):
    yy = 525 + i*32
    col = '#667085' if i == 0 else '#17212b'
    d.text((240, yy), a, font=font, fill=col)
    d.text((660, yy), b, font=font, fill=col)
    d.text((900, yy), c, font=font, fill=('#b42318' if i in (1,2,4,5,6) else '#067647'))
text(215, 790, 'Кампании', 27, '#17212b', 'bold')
text(230, 835, '• Brand Search — CPA 620 ₽\n• Crypto Banking — CPA 1 040 ₽\n• USDT/USDC — CPA вырос на 34%', 23, spacing=13)

bubble(920, 400)
d.rounded_rectangle((215, 955, 1100, 1100), radius=14, fill='#fff3cd')
text(240, 977, '⚠️  Требует внимания', 27, '#6b4f00', 'bold')
text(250, 1022, '• 41 300 ₽ расхода без конверсий\n• Мобильная конверсия снизилась на 19%\n• Два объявления ограничены модерацией', 22, '#4b3a00', spacing=10)
text(215, 1130, 'Рекомендации', 27, '#17212b', 'bold')
text(230, 1175, '1. Добавить минус-фразы по нецелевым запросам.\n2. Проверить мобильную посадочную страницу.\n3. Перераспределить бюджет в кампании с устойчивым CPA.', 22, spacing=12)
text(185, 1345, 'Макет интерфейса. Значения приведены только для демонстрации.', 20, '#9fb0c0')

im.save(OUT, quality=95)
print(OUT)
