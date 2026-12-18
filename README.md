<div align="center">

<a href="https://linuxcli.ir"><img src="images/cover.webp" alt="جلد کتاب «خط فرمان لینوکس»، ترجمهٔ فارسی The Linux Command Line" width="230"></a>

# خط فرمان لینوکس — ترجمهٔ فارسی The Linux Command Line

**کتاب کامل و رایگان آموزش خط فرمان لینوکس، پوسته Bash و اسکریپت‌نویسی شل**

[![مجوز CC BY-NC-ND 3.0](https://img.shields.io/badge/license-CC%20BY--NC--ND%203.0-lightgrey.svg)](LICENSE)
[![آخرین انتشار](https://img.shields.io/github/v/release/linux-command-line/tlcl-persian?label=release)](https://github.com/linux-command-line/tlcl-persian/releases/latest)
[![ساخت PDF](https://github.com/linux-command-line/tlcl-persian/actions/workflows/build.yml/badge.svg)](https://github.com/linux-command-line/tlcl-persian/actions/workflows/build.yml)
[![تارنمای کتاب](https://img.shields.io/badge/website-linuxcli.ir-0b6e4f.svg)](https://linuxcli.ir)
[![زبان: فارسی](https://img.shields.io/badge/language-%D9%81%D8%A7%D8%B1%D8%B3%DB%8C-informational.svg)](https://linuxcommandline.ir)

[مطالعهٔ آنلاین](https://linuxcommandline.ir) ·
[دانلود PDF](https://github.com/linux-command-line/tlcl-persian/releases/latest/download/tlcl-persian-1st-edition.pdf) ·
[فهرست فصل‌ها](docs/outline.md) ·
[ساخت از منبع](docs/BUILDING.md) ·
[گزارش خطا](https://github.com/linux-command-line/tlcl-persian/issues/new/choose) ·
[English](README.en.md)

</div>

<div dir="rtl">

## دربارهٔ کتاب

«خط فرمان لینوکس» ترجمهٔ فارسی کتاب *The Linux Command Line* نوشتهٔ ویلیام شاتس (William E. Shotts, Jr.) است؛ کتابی که آموزش لینوکس را از اولین فرمان تا نوشتن اسکریپت‌های پوسته پیش می‌برد. این ترجمه را [محمد مهدی‌نژاد](https://mohammadmehdinejad.ir) با اجازهٔ کتبی نویسنده انجام داده است و بر پایهٔ ششمین نسخهٔ اینترنتی کتاب (۲۴٫۱۱، ۱ نوامبر ۲۰۲۴) است.

اگر تازه با لینوکس آشنا شده‌اید، از «پوسته چیست؟» شروع کنید. اگر کار می‌کنید و می‌خواهید دستورهایتان را منظم‌تر و سریع‌تر بنویسید، بخش‌های بازهدایت، عبارت‌های منظم، پردازش متن و اسکریپت‌نویسی را باز کنید. کتاب مثال‌محور است و بیشتر مثال‌ها را می‌شود همان لحظه در ترمینال اجرا کرد.

این مخزن **منبع LaTeX** کتاب (متن ۳۶ فصل، قلم‌ها، تصویرها و ابزار ساخت) را نگه می‌دارد. فایل PDF در [انتشارها](https://github.com/linux-command-line/tlcl-persian/releases) و نسخهٔ آنلاین در [linuxcommandline.ir](https://linuxcommandline.ir) است.

## از کجا شروع کنم؟

| می‌خواهم… | پیوند |
|---|---|
| کتاب را آنلاین بخوانم | [linuxcommandline.ir](https://linuxcommandline.ir) |
| فایل PDF بگیرم | [tlcl-persian-1st-edition.pdf](https://github.com/linux-command-line/tlcl-persian/releases/latest/download/tlcl-persian-1st-edition.pdf) |
| ببینم کتاب چه فصل‌هایی دارد | [فهرست فصل‌ها](docs/outline.md) یا جدول پایین همین صفحه |
| غلطی را گزارش کنم یا پیشنهادی بدهم | [issue تازه](https://github.com/linux-command-line/tlcl-persian/issues/new/choose) و [راهنمای مشارکت](CONTRIBUTING.md) |
| PDF را از روی منبع خودم بسازم | [docs/BUILDING.md](docs/BUILDING.md) |
| بدانم متن LaTeX چه قراردادهایی دارد | [docs/TYPESETTING.md](docs/TYPESETTING.md) |

## دانلود

| فایل | قطع | حجم | دریافت |
|---|---|---:|---|
| `tlcl-persian-1st-edition.pdf` | A4، ۶۹۷ صفحه | حدود ۵ مگابایت | [آخرین نسخه](https://github.com/linux-command-line/tlcl-persian/releases/latest/download/tlcl-persian-1st-edition.pdf) · [v1.0.0](https://github.com/linux-command-line/tlcl-persian/releases/download/v1.0.0/tlcl-persian-1st-edition.pdf) |

پیوند «آخرین نسخه» همیشه به جدیدترین انتشار می‌رود؛ برای ارجاع پایدار، پیوند نسخهٔ ثابت (v1.0.0) را بردارید. تاریخچهٔ نسخه‌ها در [CHANGELOG.md](CHANGELOG.md) است. فایل رایگان است.

## در این کتاب چه یاد می‌گیرید؟

کتاب چهار بخش دارد:

1. **یادگیری پوسته (فصل ۱ تا ۱۰):** پوسته و ترمینال، پیمایش در سیستم فایل، بررسی سیستم، کار با فایل‌ها و دایرکتوری‌ها، شناخت فرمان‌ها، بازهدایت ورودی و خروجی، گسترش‌های پوسته، میان‌برهای صفحه‌کلید، مجوزهای فایل و مدیریت پردازش‌ها.
2. **پیکربندی و محیط (فصل ۱۱ تا ۱۳):** متغیرهای محیطی و فایل‌های راه‌اندازی، ویرایشگر vi، و سفارشی‌کردن اعلان پوسته.
3. **وظایف رایج و ابزارهای ضروری (فصل ۱۴ تا ۲۳):** مدیریت بسته، دستگاه‌های ذخیره‌سازی، شبکه، جست‌وجوی فایل، بایگانی و پشتیبان‌گیری، عبارت‌های منظم، پردازش متن، قالب‌بندی خروجی، چاپ و کامپایل برنامه‌ها.
4. **نگارش اسکریپت‌های پوسته (فصل ۲۴ تا ۳۶):** نوشتن اولین اسکریپت، طراحی بالا به پایین، شرط‌ها و حلقه‌ها (`if`، `case`، `while`، `until`، `for`)، ورودی از صفحه‌کلید، پارامترهای موضعی، رشته‌ها و اعداد، آرایه‌ها و ترفندهای ویژه.

فرمان‌هایی که در متن آموزش داده یا به‌کار برده می‌شوند، از جمله: `ls`، `cd`، `cp`، `mv`، `rm`، `mkdir`، `find`، `locate`، `grep`، `sed`، `sort`، `uniq`، `cut`، `paste`، `join`، `diff`، `patch`، `tr`، `tar`، `gzip`، `bzip2`، `zip`، `rsync`، `ssh`، `ftp`، `chmod`، `chown`، `umask`، `sudo`، `su`، `ps`، `top`، `kill`، `vi`، `nano`، `make`، `apt`، `dpkg`، `rpm`، `dnf`، `aspell`، `groff`، `lpr`، `getopts`، `printf`، `read`، `test`، `declare`، `bc`، `fsck` و `dd`.

## فهرست فصل‌ها

| فصل | عنوان اصلی (English) | |
|---|---|---|
| **یادگیری پوسته** | | **فصل‌های 1 تا 10** |
| 1. [مفاهیم بنیادین پوسته (Shell)](chapters/chapter-01.tex) | What Is the Shell? | [منبع](chapters/chapter-01.tex) |
| 2. [پیمایش در سیستم فایل (Navigation)](chapters/chapter-02.tex) | Navigation | [منبع](chapters/chapter-02.tex) |
| 3. [کاوش در اجزای سیستم](chapters/chapter-03.tex) | Exploring the System | [منبع](chapters/chapter-03.tex) |
| 4. [کار با فایل‌ها و دایرکتوری‌ها](chapters/chapter-04.tex) | Manipulating Files and Directories | [منبع](chapters/chapter-04.tex) |
| 5. [واکاوی ماهیت و کاربرد فرمان‌ها](chapters/chapter-05.tex) | Working with Commands | [منبع](chapters/chapter-05.tex) |
| 6. [بازهدایت جریان‌های ورودی و خروجی (I/O Redirection)](chapters/chapter-06.tex) | Redirection | [منبع](chapters/chapter-06.tex) |
| 7. [دیدن جهان از دید پوسته](chapters/chapter-07.tex) | Seeing the World as the Shell Sees It | [منبع](chapters/chapter-07.tex) |
| 8. [تکنیک‌های پیشرفته تعامل با صفحه‌کلید](chapters/chapter-08.tex) | Advanced Keyboard Tricks | [منبع](chapters/chapter-08.tex) |
| 9. [مجوزها (Permissions)](chapters/chapter-09.tex) | Permissions | [منبع](chapters/chapter-09.tex) |
| 10. [مدیریت پردازش‌ها (Processes)](chapters/chapter-10.tex) | Processes | [منبع](chapters/chapter-10.tex) |
| **پیکربندی و محیط** | | **فصل‌های 11 تا 13** |
| 11. [محیط (The Environment)](chapters/chapter-11.tex) | The Environment | [منبع](chapters/chapter-11.tex) |
| 12. [ویرایشگر متنی vi(m)](chapters/chapter-12.tex) | A Gentle Introduction to vi | [منبع](chapters/chapter-12.tex) |
| 13. [شخصی‌سازی اعلان خط فرمان (Shell Prompt)](chapters/chapter-13.tex) | Customizing the Prompt | [منبع](chapters/chapter-13.tex) |
| **وظایف رایج و ابزارهای ضروری** | | **فصل‌های 14 تا 23** |
| 14. [مدیریت بسته‌های نرم‌افزاری](chapters/chapter-14.tex) | Package Management | [منبع](chapters/chapter-14.tex) |
| 15. [زیرساخت‌ها و ابزارهای مدیریت رسانه‌های ذخیره‌سازی](chapters/chapter-15.tex) | Storage Media | [منبع](chapters/chapter-15.tex) |
| 16. [مدیریت و پیکربندی شبکه](chapters/chapter-16.tex) | Networking | [منبع](chapters/chapter-16.tex) |
| 17. [استراتژی‌های جست‌وجوی فایل](chapters/chapter-17.tex) | Searching for Files | [منبع](chapters/chapter-17.tex) |
| 18. [آرشیو‌سازی و پشتیبان‌گیری](chapters/chapter-18.tex) | Archiving and Backup | [منبع](chapters/chapter-18.tex) |
| 19. [عبارات باقاعده (Regular Expressions)](chapters/chapter-19.tex) | Regular Expressions | [منبع](chapters/chapter-19.tex) |
| 20. [پردازش متن](chapters/chapter-20.tex) | Text Processing | [منبع](chapters/chapter-20.tex) |
| 21. [پیکربندی و قالب‌بندی خروجی](chapters/chapter-21.tex) | Formatting Output | [منبع](chapters/chapter-21.tex) |
| 22. [مدیریت عملیات چاپ](chapters/chapter-22.tex) | Printing | [منبع](chapters/chapter-22.tex) |
| 23. [کامپایل نرم‌افزار](chapters/chapter-23.tex) | Compiling Programs | [منبع](chapters/chapter-23.tex) |
| **نگارش اسکریپت‌های پوسته** | | **فصل‌های 24 تا 36** |
| 24. [نگارش نخستین اسکریپت](chapters/chapter-24.tex) | Writing Your First Script | [منبع](chapters/chapter-24.tex) |
| 25. [آغاز پروژه عملی](chapters/chapter-25.tex) | Starting a Project | [منبع](chapters/chapter-25.tex) |
| 26. [طراحی سلسله‌مراتبی و روش‌شناسی بالا به پایین](chapters/chapter-26.tex) | Top-Down Design | [منبع](chapters/chapter-26.tex) |
| 27. [کنترل جریان با شاخه‌بندی if](chapters/chapter-27.tex) | Flow Control: Branching with if | [منبع](chapters/chapter-27.tex) |
| 28. [خواندن ورودی از صفحه‌کلید](chapters/chapter-28.tex) | Reading Keyboard Input | [منبع](chapters/chapter-28.tex) |
| 29. [کنترل جریان با ساختارهای تکرار while و until](chapters/chapter-29.tex) | Flow Control: Looping with while / until | [منبع](chapters/chapter-29.tex) |
| 30. [عیب‌یابی و رفع خطا](chapters/chapter-30.tex) | Troubleshooting | [منبع](chapters/chapter-30.tex) |
| 31. [کنترل جریان با شاخه‌بندی case](chapters/chapter-31.tex) | Flow Control: Branching with case | [منبع](chapters/chapter-31.tex) |
| 32. [پارامترهای موقعیتی (Positional Parameters)](chapters/chapter-32.tex) | Positional Parameters | [منبع](chapters/chapter-32.tex) |
| 33. [کنترل جریان با حلقه for](chapters/chapter-33.tex) | Flow Control: Looping with for | [منبع](chapters/chapter-33.tex) |
| 34. [پردازش رشته‌ها و محاسبات عددی](chapters/chapter-34.tex) | Strings and Numbers | [منبع](chapters/chapter-34.tex) |
| 35. [آرایه‌ها (Arrays)](chapters/chapter-35.tex) | Arrays | [منبع](chapters/chapter-35.tex) |
| 36. [مفاهیم تکمیلی و سناریوهای خاص](chapters/chapter-36.tex) | Exotica | [منبع](chapters/chapter-36.tex) |

نسخهٔ قابل‌جست‌وجو و با پیوند به فایل هر فصل: [docs/outline.md](docs/outline.md).

## ویژگی‌های این ترجمه

- **مفاهیم، نه فقط واژه:** معادل انگلیسی اصطلاح‌های مهم کنار ترجمهٔ فارسی آمده است تا هنگام جست‌وجو در اینترنت و خواندن راهنماهای انگلیسی گیج نشوید.
- **فرمان‌ها و فایل‌ها جدا از متن:** نام فرمان‌ها و فایل‌ها با قلم تک‌فاصله و جهت چپ‌به‌راست آمده و با متن فارسی قاطی نمی‌شود.
- **یادآوری و هشدار:** نکته‌ها و هشدارها در کادرهای جدا آمده‌اند و لابه‌لای متن گم نمی‌شوند.
- **قلم‌های آزاد:** وزیرمتن برای متن فارسی و Liberation برای متن لاتین و کد، هر دو با مجوز SIL OFL ([جزئیات](fonts/README.md)).
- **منبع باز و قابل‌بازسازی:** PDF با یک فرمان از روی منبع ساخته می‌شود و هر تغییر در GitHub بررسی می‌شود.

## ساخت PDF از منبع

به TeX Live (با XeLaTeX و بستهٔ xepersian) و `latexmk` نیاز دارید. روی اوبونتو و دبیان:

<div dir="ltr">

```bash
sudo apt install texlive-xetex texlive-lang-arabic texlive-lang-other \
                 texlive-latex-extra texlive-fonts-recommended texlive-science latexmk

git clone https://github.com/linux-command-line/tlcl-persian.git
cd tlcl-persian
make            # build/tlcl-persian-1st-edition.pdf
```

</div>

دستورهای دیگر: `make check` (بررسی ساختار، بدون نیاز به TeX)، `make stats`، `make outline`، `make watch`، `make clean`. راهنمای کامل، از جمله ویندوز، مک و عیب‌یابی: [docs/BUILDING.md](docs/BUILDING.md).

> فایل PDF منتشرشده در Releases با ابزار دیگری صفحه‌آرایی شده است؛ پس شمارهٔ صفحه‌ها و شکستن خط‌ها در PDFی که از منبع LaTeX می‌سازید ممکن است با آن فرق کند. متن هر دو یکی است.

## ساختار مخزن

<div dir="ltr">

```text
tlcl-persian/
├── main.tex            فایل اصلی؛ ترتیب بخش‌ها و فصل‌ها
├── preamble/           بسته‌ها، قلم‌ها، قالب صفحه، ماکروها، فرادادهٔ PDF
├── frontmatter/        صفحهٔ عنوان، حق نشر، پیشگفتار، پیش‌گفتار مترجم
├── parts/              عنوان چهار بخش کتاب
├── chapters/           chapter-01.tex تا chapter-36.tex
├── backmatter/         موخره
├── images/             شکل‌ها و جلد
├── fonts/              قلم‌ها و مجوزشان
├── docs/               فهرست فصل‌ها، راهنمای ساخت و قراردادهای TeX، تصویر پیش‌نمایش
├── tools/check.py      بررسی ساختار و آمار منبع (بدون نیاز به TeX)
├── Makefile, latexmkrc ساخت
└── .github/            قالب issue و PR، ساخت و انتشار خودکار PDF
```

</div>

## گزارش خطا و مشارکت

غلط املایی، خطای ترجمه، اصطلاح نامناسب یا مشکل در PDF دیدید؟ از [این صفحه](https://github.com/linux-command-line/tlcl-persian/issues/new/choose) یک issue باز کنید و فصل و جمله را بنویسید. برای ارسال اصلاح مستقیم، [CONTRIBUTING.md](CONTRIBUTING.md) را بخوانید. چون کتاب با مجوز «بدون اثر مشتق» منتشر شده، این مخزن برای **اصلاح خطاهای همین ترجمه** است، نه برای ساخت نسخه‌های جدا. مترجم از طریق [MohammadMehdinejad@Proton.Me](mailto:MohammadMehdinejad@Proton.Me) هم پیام می‌پذیرد.

## مجوز و ارجاع

ترجمهٔ فارسی با اجازهٔ کتبی نویسنده و تحت [CC BY-NC-ND 3.0](https://creativecommons.org/licenses/by-nc-nd/3.0/) منتشر شده است. متن اصلی © William E. Shotts, Jr. و ترجمه © محمد مهدی‌نژاد است.

- مجاز است: دانلود، مطالعه و چاپ برای استفادهٔ شخصی و آموزشی؛ بازنشر بدون تغییر و غیرتجاری با ذکر نام نویسنده و مترجم؛ نقل کوتاه با ذکر منبع.
- مجاز نیست: فروش یا هر استفادهٔ تجاری؛ انتشار نسخهٔ ویرایش‌شده یا اثر مشتق؛ حذف نام نویسنده یا مترجم.
- برای دورهٔ پولی، اقتباس یا چاپ تجاری، پیش از هر کاری از مترجم اجازه بگیرید.

قلم‌های داخل `fonts/` مجوز خودشان (SIL OFL 1.1) را دارند؛ جزئیات در [fonts/README.md](fonts/README.md).

برای ارجاع از دکمهٔ «Cite this repository» ستون کناری گیت‌هاب ([CITATION.cff](CITATION.cff)) یا این نمونهٔ BibTeX استفاده کنید:

<div dir="ltr">

```bibtex
@book{shotts-tlcl-fa,
  author     = {Shotts, William E., Jr.},
  title      = {The Linux Command Line (Persian edition)},
  translator = {Mehdinejad, Mohammad},
  edition    = {1st Persian edition, based on the 6th internet edition (24.11)},
  language   = {persian},
  url        = {https://linuxcli.ir},
  note       = {CC BY-NC-ND 3.0. Translated with the permission of the author}
}
```

</div>

## پرسش‌های پرتکرار

**کتاب رایگان است؟**
بله. PDF و نسخهٔ آنلاین رایگان‌اند.

**اصل انگلیسی کتاب کجاست؟**
در [linuxcommand.org](https://linuxcommand.org/tlcl.php). این ترجمه جای متن اصلی را نمی‌گیرد؛ اگر تفاوتی دیدید، متن اصلی مرجع است.

**برای خواندن کتاب لینوکس لازم است؟**
بله، بهتر است یک سیستم لینوکسی در دسترس باشد (نصب روی رایانه، ماشین مجازی یا WSL در ویندوز)، چون بیشتر مثال‌ها را باید خودتان اجرا کنید. پیش‌نیاز دیگری لازم نیست.

**چرا PDF با نسخهٔ ساخته‌شده از منبع فرق می‌کند؟**
فایل منتشرشده در Releases جدا صفحه‌آرایی شده و منبع این مخزن LaTeX است. متن یکی است ولی صفحه‌بندی ممکن است فرق کند.

**می‌توانم کتاب را چاپ کنم؟**
برای استفادهٔ شخصی و آموزشی بله. چاپ و فروش تجاری بدون اجازه ممکن نیست.

**می‌توانم متن را ویرایش و نسخهٔ خودم را منتشر کنم؟**
نه؛ مجوز «بدون اثر مشتق» اجازه نمی‌دهد. اصلاح‌ها را به‌صورت pull request به همین مخزن بفرستید.

**مناسب شروع کار با Bash و اسکریپت‌نویسی است؟**
بله. بخش چهارم کتاب از نوشتن اولین اسکریپت تا آرایه‌ها و رشته‌ها را در ۱۳ فصل پوشش می‌دهد.

## پیوندها

- تارنمای کتاب: [linuxcli.ir](https://linuxcli.ir) · مطالعهٔ آنلاین: [linuxcommandline.ir](https://linuxcommandline.ir)
- مخزن: [issues](https://github.com/linux-command-line/tlcl-persian/issues) · [انتشارها](https://github.com/linux-command-line/tlcl-persian/releases) · [Actions](https://github.com/linux-command-line/tlcl-persian/actions)
- کتاب اصلی: [linuxcommand.org/tlcl.php](https://linuxcommand.org/tlcl.php)
- مترجم: [mohammadmehdinejad.ir](https://mohammadmehdinejad.ir)

</div>

---

<div dir="ltr">

### English summary

**The Linux Command Line — Persian (Farsi) translation.** This repository contains the LaTeX source of the Persian translation of *The Linux Command Line* by William E. Shotts, Jr., translated by Mohammad Mehdinejad with the author's permission and based on the sixth internet edition (24.11). The book covers the shell, navigation, files and directories, redirection, permissions, processes, the environment, vi, package management, storage, networking, searching, archiving, regular expressions, text processing, printing, compiling, and shell scripting with `if`, `case`, `while`, `for`, arrays, and strings.

Read online at [linuxcommandline.ir](https://linuxcommandline.ir), download the [PDF](https://github.com/linux-command-line/tlcl-persian/releases/latest/download/tlcl-persian-1st-edition.pdf), or build it with `make`. Licensed under [CC BY-NC-ND 3.0](LICENSE). More in [README.en.md](README.en.md).

</div>
