"""
split_book.py — تقسيم PDF إلى فصول بناءً على bookmarks
الاستخدام: python3 split_book.py <ملف.pdf> <مجلد_الإخراج>
"""

import fitz  # PyMuPDF
import os
import sys


def split_by_bookmarks(pdf_path, output_folder):
    doc = fitz.open(pdf_path)
    toc = doc.get_toc()

    if not toc:
        print("مفيش bookmarks — هنقسم كل 50 صفحة.")
        split_by_pages(pdf_path, output_folder)
        return

    main_chapters = [(title, page) for level, title, page in toc if level == 1]

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    print(f"لقيت {len(main_chapters)} فصل رئيسي.")

    for i, (title, start_page) in enumerate(main_chapters):
        if i + 1 < len(main_chapters):
            end_page = main_chapters[i + 1][1] - 2
        else:
            end_page = doc.page_count - 1

        safe_title = "".join(
            c if c.isalnum() or c in " _-" else "_" for c in title
        ).strip()[:60]
        filename = f"{i+1:02d}_{safe_title}.pdf"
        output_path = os.path.join(output_folder, filename)

        new_doc = fitz.open()
        new_doc.insert_pdf(doc, from_page=start_page - 1, to_page=end_page)
        new_doc.save(output_path)
        new_doc.close()

        pages = end_page - start_page + 2
        print(f"  [{i+1}/{len(main_chapters)}] {safe_title} — {pages} صفحة")

    doc.close()
    print(f"\nتم! الملفات في: {output_folder}")


def split_by_pages(pdf_path, output_folder, chunk_size=50):
    doc = fitz.open(pdf_path)
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    chunk = 0
    for start in range(0, doc.page_count, chunk_size):
        end = min(start + chunk_size - 1, doc.page_count - 1)
        chunk += 1
        filename = f"part_{chunk:02d}_pages_{start+1}_to_{end+1}.pdf"
        output_path = os.path.join(output_folder, filename)

        new_doc = fitz.open()
        new_doc.insert_pdf(doc, from_page=start, to_page=end)
        new_doc.save(output_path)
        new_doc.close()
        print(f"  Part {chunk}: {start+1} → {end+1}")

    doc.close()
    print(f"\nتم! الملفات في: {output_folder}")


def merge_pdfs(input_files, output_file):
    """دمج عدة PDFs في ملف واحد"""
    merged = fitz.open()
    for f in input_files:
        if os.path.exists(f):
            doc = fitz.open(f)
            merged.insert_pdf(doc)
            doc.close()
            print(f"  ✓ {f}")
        else:
            print(f"  ✗ مش موجود: {f}")
    merged.save(output_file)
    merged.close()
    print(f"محفوظ: {output_file}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("الاستخدام: python3 split_book.py <ملف.pdf> <مجلد>")
        print("مثال:      python3 split_book.py stahl.pdf stahl_chapters")
        sys.exit(1)

    split_by_bookmarks(sys.argv[1], sys.argv[2])
