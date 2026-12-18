<div dir="rtl">

# تاریخچهٔ تغییرها

شکل این فایل از [Keep a Changelog](https://keepachangelog.com/fa/1.1.0/) الهام گرفته است. فایل‌های هر انتشار در [صفحهٔ انتشارها](https://github.com/linux-command-line/tlcl-persian/releases) است.

## [منتشرنشده]

### افزوده شد
- `Makefile` تازه با خروجی در `build/`، دستورهای `check`، `stats`، `outline`، `watch` و `clean`، و فایل `latexmkrc`.
- `tools/check.py`: بررسی ساختار منبع (فصل‌ها، بخش‌ها، تصویرها، قلم‌ها، نویسه‌های عربی، توازن `\begin`/`\end`) و آمار، بدون نیاز به TeX.
- ساخت خودکار PDF روی هر push و pull request، و بارگذاری PDF روی انتشار هنگام ساخت برچسب نسخه (`.github/workflows`).
- مستندات: فهرست فصل‌ها با عنوان انگلیسی (`docs/outline.md`)، راهنمای ساخت، قراردادهای TeX.
- README فارسی و انگلیسی، `CITATION.cff`، راهنمای مشارکت، آیین رفتار، قالب issue و pull request، Dependabot برای GitHub Actions.
- مجوز قلم‌ها (SIL OFL) و توضیح آن‌ها در `fonts/README.md`.

### تغییر کرد
- فرادادهٔ PDF (عنوان، نویسنده، کلیدواژه‌ها) پس از بارگذاری `xepersian` تنظیم می‌شود تا فاصله‌ها در عنوان و کلیدواژه‌ها حذف نشوند. ظاهر صفحه‌ها تغییری نکرده است.
- نام و محل خروجی ساخت: `build/tlcl-persian-1st-edition.pdf` (پیش‌تر `linux-command-line.pdf` در ریشه).

## [1.0.0] — ویراست نخست

نخستین انتشار ترجمهٔ فارسی؛ بر پایهٔ ششمین نسخهٔ اینترنتی کتاب (۲۴٫۱۱، ۱ نوامبر ۲۰۲۴). تاریخ ویراست نخست در تاریخچهٔ نسخه‌های کتاب «۲۰ خرداد ۱۴۰۴» ثبت شده است.

- فایل PDF: `tlcl-persian-1st-edition.pdf`.
- ۳۶ فصل در چهار بخش، شکل‌ها و صفحهٔ حق نشر.

[منتشرنشده]: https://github.com/linux-command-line/tlcl-persian/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/linux-command-line/tlcl-persian/releases/tag/v1.0.0

</div>
