# ساخت PDF از منبع

PDF با **XeLaTeX** و بستهٔ **xepersian** ساخته می‌شود. قلم‌ها داخل مخزن هستند (`fonts/`) و به قلم‌های نصب‌شدهٔ سیستم نیازی نیست.

## اوبونتو و دبیان (آزموده‌شده)

<div dir="ltr">

```bash
sudo apt update
sudo apt install texlive-xetex texlive-lang-arabic texlive-lang-other \
                 texlive-latex-extra texlive-fonts-recommended texlive-science latexmk

git clone https://github.com/linux-command-line/tlcl-persian.git
cd tlcl-persian
make
```

</div>

خروجی: `build/tlcl-persian-1st-edition.pdf`. ساخت کامل روی یک رایانهٔ معمولی حدود یک تا دو دقیقه طول می‌کشد.

## دستورهای Makefile

| دستور | کار |
|---|---|
| `make` | ساخت PDF (پیش از آن `tools/check.py` را اجرا می‌کند) |
| `make check` | بررسی ساختار منبع؛ فقط پایتون ۳٫۸ به بالا لازم است |
| `make stats` | شمار فصل، لیست کد، جدول، شکل و واژه |
| `make outline` | ساخت دوبارهٔ `docs/outline.md` |
| `make watch` | ساخت دوباره با هر ذخیره (`latexmk -pvc`) |
| `make clean` | پاک‌کردن پوشهٔ `build/` |

نام خروجی را می‌توان عوض کرد: `make NAME=my-test`.

## ویندوز، مک و Overleaf

این‌ها را من آزمایش نکرده‌ام؛ راهنمای زیر فقط جهت کلی است.

- **ویندوز:** ساده‌ترین راه WSL با اوبونتو و همان دستورهای بالاست. روش دیگر MiKTeX با نصب `xepersian` و `bidi` و اجرای `latexmk -xelatex main.tex` است.
- **مک:** MacTeX یا BasicTeX؛ بسته‌های `xepersian` و `bidi` و بقیه را با `tlmgr install` اضافه کنید.
- **Overleaf:** پروژه را بارگذاری کنید و کامپایلر را روی **XeLaTeX** بگذارید و فایل اصلی را `main.tex` تعیین کنید.

در هر حالت باید ساخت را از **ریشهٔ مخزن** انجام دهید، چون مسیر قلم‌ها و تصویرها نسبی است (`fonts/`، `images/`).

## هشدارهای متداول

ساخت فعلی چند نوع هشدار می‌دهد که ساخت را متوقف نمی‌کنند:

- `Overfull \hbox` و `Underfull \hbox`: خط‌های تنگ یا گشاد.
- `Package fancyhdr Warning: \headheight is too small`: بالای صفحه‌ها.
- `Font shape ... undefined`: شکل مورّب قلم وزیرمتن وجود ندارد و جایگزین می‌شود.

فقط خطا (`!` یا `Fatal`) ساخت را متوقف می‌کند و `latexmk` آن را با `-halt-on-error` نشان می‌دهد؛ لاگ کامل در `build/tlcl-persian-1st-edition.log` است.

## عیب‌یابی

| پیام | علت و راه‌حل |
|---|---|
| `File 'xepersian.sty' not found` | بستهٔ `texlive-lang-arabic` (یا `texlive-lang-other`) نصب نیست |
| `File 'bidi.sty' not found` | بستهٔ `texlive-xetex` یا معادلش را نصب کنید |
| `Font ... cannot be found` | ساخت را خارج از ریشهٔ مخزن اجرا کرده‌اید، یا پوشهٔ `fonts/` ناقص است (`make check` را بزنید) |
| `latexmk: command not found` | `latexmk` را نصب کنید |
| فهرست مطالب خالی یا شماره‌ها `??` | یک‌بار دیگر `make` را اجرا کنید؛ `latexmk` خودش چند بار کامپایل می‌کند ولی اجرای ناقص آن را مختل می‌کند. در صورت ادامه، `make clean` و دوباره `make` |

## تفاوت با PDF منتشرشده

فایل PDF موجود در [Releases](https://github.com/linux-command-line/tlcl-persian/releases) با ابزار دیگری صفحه‌آرایی شده، نه با این منبع LaTeX. متن یکی است ولی شمارهٔ صفحه‌ها و شکستن خط‌ها فرق دارد. اگر قرار است PDF آینده از همین منبع ساخته شود، گردش‌کار [`release.yml`](../.github/workflows/release.yml) آن را هنگام ایجاد برچسب (tag) نسخه به انتشار اضافه می‌کند.

[بازگشت به صفحهٔ اصلی](../README.md)
