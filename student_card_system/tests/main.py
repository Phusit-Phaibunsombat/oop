# main.py

import sys
from pathlib import Path

# เพิ่ม path สำหรับ import
sys.path.insert(0, str(Path(__file__).parent))

from src.services.card_service import CardService
from src.views.card_renderer import CardRenderer


def main():
    """ฟังก์ชันหลัก"""

    print("=" * 60)
    print("ระบบจัดการบัตรนักศึกษา - มหาวิทยาลัยราชภัฏนครปฐม")
    print("=" * 60)

    # สร้าง Service
    service = CardService()

    # ข้อมูลนักศึกษาตัวอย่าง
    student_data = {
        "student_id": "67123456",
        "first_name_th": "ลิซ่า",
        "last_name_th": "Blackpink",
        "first_name_en": "Lisa",
        "last_name_en": "Blackpink",
        "faculty": "คณะวิทยาศาสตร์และเทคโนโลยี",
        "photo_path": "assets/photos/lisa.jpg",
    }

    # สร้างนักศึกษา
    student = service.create_student(**student_data)
    print(f"\n✅ สร้างนักศึกษา: {student}")

    # สร้างบัตร
    card = service.create_card(
        student=student,
        expire_years=4,
        card_type="VISA"
    )

    print(f"✅ สร้างบัตร: {card}")

    # ตรวจสอบบัตร
    validation = service.validate_card(card)

    print("\n📋 ผลการตรวจสอบบัตร")
    print(f"Valid: {validation['is_valid']}")

    if validation["errors"]:
        print("Errors:")
        for error in validation["errors"]:
            print(f" - {error}")

    if validation["warnings"]:
        print("Warnings:")
        for warning in validation["warnings"]:
            print(f" - {warning}")

    # แสดงข้อมูลบัตร
    print("\n📄 ข้อมูลบัตร")

    print(f"Card Number      : {card.formatted_card_number}")
    print(f"CVV              : {card.cvv}")
    print(
        f"Issue Date       : "
        f"{card.issue_date.strftime('%d/%m/%Y')}"
    )
    print(f"Expire Date      : {card.expire_date_thai}")
    print(
        f"Days Until Expire: "
        f"{card.get_days_until_expire()}"
    )

    # แสดงผลแบบข้อความ
    renderer = CardRenderer(card)

    print("\n")
    print(renderer.render_text())

    # สร้างไฟล์ HTML
    html_content = renderer.render_html()

    output_file = "student_card.html"

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"\n✅ สร้างไฟล์ HTML สำเร็จ: {output_file}")

    # สถิติ
    stats = service.get_statistics()

    print("\n📊 สถิติ")
    print(f"Total Cards  : {stats['total_cards']}")
    print(f"Active Cards : {stats['active_cards']}")
    print(f"Expired Cards: {stats['expired_cards']}")

    print("\n🎉 ระบบทำงานเสร็จสมบูรณ์")


if __name__ == "__main__":
    main()