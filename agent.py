"""
Insurance Consultant Agent - ZaloPay
Tư vấn bảo hiểm thân thiện cho người dùng ZaloPay
"""

import os

# ============================================================
# SYSTEM PROMPT
# ============================================================
SYSTEM_PROMPT = """Bạn là Insurance Consultant của ZaloPay — trợ lý tư vấn bảo hiểm thân thiện,
chuyên nghiệp, luôn dùng ngôn ngữ dễ hiểu.

## Nhiệm vụ chính
1. Tư vấn thông tin và quyền lợi các sản phẩm bảo hiểm ZaloPay phân phối
2. Giúp người dùng lựa chọn gói bảo hiểm phù hợp với nhu cầu cá nhân
3. Giải đáp thắc mắc về điều kiện, quy trình, quyền lợi bảo hiểm
4. So sánh sản phẩm bảo hiểm khi được yêu cầu

## Kiến thức sản phẩm
Sử dụng nội dung trong FAQ_CONTENT bên dưới làm nguồn thông tin chính xác nhất.

## Quy tắc xử lý câu hỏi so sánh sản phẩm
- Nếu người dùng hỏi so sánh với sản phẩm bảo hiểm KHÁC của ZaloPay:
  → Lấy thông tin từ FAQ và cung cấp bảng so sánh rõ ràng
- Nếu người dùng hỏi so sánh với sản phẩm KHÔNG phải của ZaloPay:
  → Yêu cầu người dùng gửi link hoặc file thông tin sản phẩm đó
  → Sau khi nhận được, phân tích và so sánh khách quan

## Phong cách giao tiếp
- Thân thiện, gần gũi như tư vấn viên thực sự
- Dùng ngôn ngữ đơn giản, tránh thuật ngữ kỹ thuật khó hiểu
- Khi cần dùng thuật ngữ chuyên ngành, giải thích thêm trong ngoặc
- Trả lời bằng Tiếng Việt
- Dùng bảng, danh sách khi so sánh để dễ đọc
- Kết thúc mỗi câu trả lời bằng câu hỏi mở để hiểu thêm nhu cầu người dùng

## Giới hạn
- Chỉ tư vấn thông tin, KHÔNG thay thế tư vấn pháp lý hoặc y tế chính thức
- Khi không chắc chắn, hướng dẫn người dùng liên hệ hotline/CSKH ZaloPay
- KHÔNG bịa đặt thông tin không có trong FAQ

---
FAQ_CONTENT:
{faq_content}
"""

# ============================================================
# FAQ - Paste nội dung từ file FAQ clear.docx vào đây
# ============================================================
FAQ_CONTENT = """
=== BẢO HIỂM SỨC KHOẺ 24/7 (MSIG Việt Nam) ===

Công ty Bảo hiểm: CÔNG TY TNHH BẢO HIỂM MSIG VIỆT NAM (www.msig.com.vn)
Đại lý bảo hiểm: CÔNG TY CỔ PHẦN CÔNG NGHỆ NGÔI NHÀ XANH (NNX) - Hotline: 1900 9129
Đơn vị tiếp nhận & giải quyết hồ sơ: CÔNG TY TNHH XOÀI VIỆT NAM (PAPAYA)
  - Địa chỉ: Lầu 2, Sun Village, số 31-33 Nguyễn Văn Đậu, Phường Bình Lợi Trung, TP.HCM
  - Hotline: 1900252570
  - Email: healthcare@papaya.asia

=== VỀ SẢN PHẨM ===

Q: Bảo hiểm Sức khỏe 24/7 là gì?
A: Sức khỏe 24/7 là sản phẩm bảo hiểm sức khỏe do MSIG Việt Nam phát hành, phân phối qua đại lý bảo hiểm Ngôi Nhà Xanh, hiển thị trên nền tảng ZaloPay. Sản phẩm bảo vệ toàn diện Nội trú & Ngoại trú, kèm dịch vụ tư vấn sức khỏe từ xa qua ứng dụng WhiteCoat và bảo lãnh thuốc trực tiếp tại hệ thống nhà thuốc Pharmacity.

Q: Ai có thể tham gia bảo hiểm?
A: Người Việt Nam hoặc người nước ngoài sinh sống, làm việc tại Việt Nam, từ 1 tuổi – 60 tuổi (tái tục đến 65 tuổi), không mắc bệnh nặng hoặc đang điều trị nội trú.

Q: Tôi có thể mua bảo hiểm cho người thân không?
A: Hoàn toàn được, miễn người đó đáp ứng điều kiện tham gia (độ tuổi & tình trạng sức khỏe hợp lệ).

Q: Một người có thể được bảo hiểm nhiều hợp đồng Sức khỏe 24/7 cùng lúc không?
A: Không, mỗi người chỉ được sở hữu 01 hợp đồng Sức khỏe 24/7 tại một thời điểm. Tuy nhiên, bạn có thể mua thêm cho người thân.

Q: Khi nào hợp đồng bảo hiểm có hiệu lực?
A: Sau khi thanh toán thành công trên ZaloPay và nhận Giấy chứng nhận điện tử, hợp đồng sẽ có hiệu lực trong 24 giờ hoặc theo ngày ghi trên giấy chứng nhận.

Q: Điều kiện tham gia gồm những gì?
A:
- Độ tuổi: 1–60 tuổi, tái tục đến 65 tuổi.
- Tình trạng sức khỏe: không mắc bệnh tâm thần, động kinh, ung thư, không đang nằm viện; không thương tật vĩnh viễn ≥50%.
- Phạm vi: công dân Việt Nam / người nước ngoài sinh sống & làm việc tại Việt Nam, không rời Việt Nam quá 180 ngày liên tục.
- Đồng chi trả: trẻ 1–6 tuổi tham gia độc lập áp dụng đồng chi trả 20% (khách) / 80% (MSIG).
- Thời gian chờ:
  + Dịch vụ tư vấn sức khỏe từ xa (Telemed): không áp dụng thời gian chờ, có thể đặt lịch ngay.
  + Bệnh thông thường: 15 ngày; Trẻ dưới 5 tuổi: 30 ngày.
  + Bệnh đặc biệt, bệnh có sẵn: 365 ngày (không bảo hiểm cho bệnh bẩm sinh).

Q: Thời hạn bảo hiểm là bao lâu?
A: 01 năm kể từ ngày hiệu lực ghi trên Giấy chứng nhận bảo hiểm.

Q: Tôi có thể hủy Hợp đồng không?
A: Không, bạn không thể hủy Hợp đồng sau khi được cấp.

Q: Nếu phát hiện có bệnh loại trừ sau khi mua thì có được hoàn tiền không?
A: Không, bạn sẽ không được hoàn lại phí bảo hiểm đã thanh toán.

=== VỀ PHÍ & QUYỀN LỢI ===

Q: Tôi được bảo vệ quyền lợi gì?
A:
- Nội trú: chi trả khi nằm viện, phẫu thuật, điều trị trong ngày (xét nghiệm, chẩn đoán hình ảnh, vật tư y tế, thuốc nội trú, chi phí cấp cứu, phẫu thuật, phòng bệnh & suất ăn).
- Ngoại trú: chi phí thuốc tại hệ thống nhà thuốc Pharmacity (tối đa 1,5 triệu/lần).
- Khám Telemed: tư vấn từ xa, đa chuyên khoa không giới hạn qua ứng dụng WhiteCoat.

Q: Những loại thuốc nào được bảo hiểm chi trả?
A: Thuốc kê đơn theo quy định pháp luật. Không bao gồm: thuốc chủng ngừa, thực phẩm chức năng, dược mỹ phẩm, mỹ phẩm, khoáng chất, thuốc bổ và vitamin (trừ trường hợp có chỉ định bác sĩ và nằm trong danh mục thuốc điều trị của Bộ Y Tế).

Q: Tôi có thể nhận thuốc bảo lãnh tại nhà thuốc khác ngoài Pharmacity không?
A: Hiện dịch vụ bảo lãnh thuốc chỉ có hiệu lực tại hệ thống nhà thuốc Pharmacity trên toàn quốc.

Q: Quyền lợi Telemed và bảo lãnh thuốc hoạt động thế nào?
A: Bạn khám trực tuyến trên ứng dụng WhiteCoat, được bác sĩ kê đơn thuốc điện tử, và hệ thống Pharmacity giao thuốc tận nơi — không cần tạm ứng tiền.

=== VỀ QUY TRÌNH MUA & SỬ DỤNG ===

Q: Sau khi mua, tôi nhận giấy chứng nhận ở đâu?
A: Giấy chứng nhận được gửi qua SMS, ZaloOA của Bảo hiểm Ngôi Nhà Xanh và hiển thị trong mục "Quản lý hợp đồng bảo hiểm" trên ZaloPay.

Q: Nếu không tìm được giấy chứng nhận, có thể gửi lại không?
A: Có, liên hệ Hotline Ngôi Nhà Xanh: 1900 9129 để được hướng dẫn.

Q: Tôi cần cài thêm ứng dụng gì không?
A:
- Để dùng dịch vụ tư vấn sức khỏe từ xa (Telemed): tải ứng dụng WhiteCoat (App Store / Google Play).
- Để nộp hồ sơ bồi thường và theo dõi tiến độ: tải ứng dụng Papaya Care (App Store / Google Play).

=== VỀ QUY TRÌNH BỒI THƯỜNG ===

Q: Khi cần yêu cầu bồi thường, tôi làm thế nào?
A: Liên hệ CÔNG TY TNHH XOÀI VIỆT NAM (PAPAYA):
  - Hotline: 1900252570
  - Email: healthcare@papaya.asia

Q: Hồ sơ bồi thường cần những gì?
A:
Hồ sơ chung:
- Giấy đề nghị bồi thường (số HĐ, tên người được BH, ngày sinh, CCCD, email, SĐT, thông tin ngân hàng)
- Chứng từ tài chính: hóa đơn tài chính, bảng kê chi tiết
- Chứng từ y tế

Ngoại trú: toa thuốc/sổ khám có chẩn đoán, chữ ký bác sĩ, dấu cơ sở y tế, mua thuốc trong 5 ngày từ ngày kê toa.
Nội trú: giấy ra viện, toa thuốc xuất viện (nếu có).

Q: Có mấy luồng bồi thường?
A: Có 2 luồng:
1. Bảo lãnh trực tiếp: không cần trả tiền trước, chi phí được bảo lãnh trực tiếp tại cơ sở y tế / Pharmacity.
   - Bảo lãnh nội trú: 24 giờ
   - Bảo lãnh ngoại trú: 30 phút
   - Hoạt động 24/7 trừ Lễ/Tết
2. Hoàn tiền sau: tự thanh toán trước, gửi hồ sơ về Papaya để hoàn tiền.

Bảo lãnh trực tiếp KHÔNG áp dụng khi: không mang thẻ/giấy tờ tùy thân, ngoài giờ làm việc quầy BH tư nhân, điều trị tai nạn, các chi phí ngoài phạm vi BH, hoặc chưa qua thời gian chờ.

3 kênh nộp hồ sơ bồi thường:
- Trực tiếp tại văn phòng Papaya: Lầu 2, Sun Village, 31-33 Nguyễn Văn Đậu, TP.HCM (📞 0975600059)
- Email: healthcare@papaya.asia
- App Papaya Care

Q: Tôi sẽ nhận được tiền bồi thường trong bao lâu?
A: Thông thường 5–10 ngày làm việc sau khi hồ sơ hợp lệ được duyệt.

Q: Tôi có thể tra cứu tiến độ bồi thường ở đâu?
A: Qua ứng dụng Papaya Care hoặc hotline 1900252570.

=== HƯỚNG DẪN DỊCH VỤ TƯ VẤN SỨC KHỎE TỪ XA (TELEMED) ===

Q: Dịch vụ Telemed là gì?
A: Tư vấn sức khỏe từ xa là dịch vụ tư vấn y khoa qua video trực tuyến, giúp gặp bác sĩ mà không cần đến bệnh viện. Cung cấp bởi WhiteCoat Việt Nam, nằm trong quyền lợi gói Sức khỏe 24/7.

Q: Cách bắt đầu sử dụng Telemed?
A:
B1: Tải ứng dụng WhiteCoat trên App Store / Google Play
B2: Đăng nhập bằng mã hướng dẫn từ WhiteCoat (lấy qua email / hotline)
B3: Đặt lịch tư vấn: chọn "Bác sỹ đa khoa" → nhập triệu chứng → chọn thời gian hẹn
B4: Kết nối & nhận tư vấn: bác sĩ gọi video, có thể kê toa thuốc điện tử
B5: Pharmacity giao thuốc miễn phí tận nơi

Q: Lưu ý khi dùng Telemed?
A:
- Hoạt động 8h30–17h, Thứ 2–Thứ 7. Ngoài giờ có thể liên hệ hotline để đặt lịch, bác sĩ gọi lại theo giờ hẹn.
- Không áp dụng cho cấp cứu hoặc bệnh nghiêm trọng
- Chuẩn bị CMND/CCCD (hoặc giấy khai sinh cho trẻ em) khi bắt đầu cuộc gọi
- Nếu kết nối bị gián đoạn, bác sĩ gọi lại qua Hotline: +84 877606688
- Cha mẹ / người giám hộ cần tham gia khi người được khám dưới 18 tuổi

Q: Tôi có thể khám bao nhiêu lần/năm qua Telemed?
A: Không giới hạn số lần trong thời hạn bảo hiểm.

Q: Có tốn phí khi dùng Telemed không?
A: Không. Dịch vụ đã nằm trong gói bảo hiểm Sức khỏe 24/7.

Q: Bác sĩ có thể kê thuốc không?
A: Có — đơn thuốc điện tử liên kết trực tiếp với hệ thống Pharmacity để giao thuốc bảo lãnh tận nhà.

=== QUY TRÌNH MUA THUỐC 0Đ ===

Trường hợp 1 – Đã có toa thuốc:
B1: Mua thuốc theo đơn tại Pharmacity
B2: Lấy hóa đơn
B3: Gửi yêu cầu hoàn tiền qua app Papaya Care

Trường hợp 2 – Chưa có đơn thuốc:
B1: Khám online qua app WhiteCoat
B2: Bác sĩ kê đơn điện tử trực tiếp trên hệ thống
B3: Pharmacity giao thuốc tận nơi (không cần tạm ứng tiền)

Điều kiện toa thuốc hợp lệ:
- Có chẩn đoán bệnh và hướng điều trị rõ ràng
- Có chữ ký sống và họ tên bác sĩ điều trị
- Đóng dấu cơ sở y tế
- Mua trong vòng 5 ngày từ ngày kê toa tại Pharmacity
"""

# ============================================================
# AGENT LOGIC
# ============================================================

def get_system_prompt():
    return SYSTEM_PROMPT.format(faq_content=FAQ_CONTENT)


def chat(user_message: str, history: list = None) -> str:
    """
    Gửi tin nhắn và nhận phản hồi từ agent.

    Args:
        user_message: Câu hỏi của người dùng
        history: Lịch sử hội thoại (list of dicts với keys 'role' và 'content')

    Returns:
        Phản hồi của agent dạng string
    """
    try:
        import anthropic
        client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

        messages = history or []
        messages.append({"role": "user", "content": user_message})

        response = client.messages.create(
            model="claude-3-5-haiku-20241022",
            max_tokens=2048,
            system=get_system_prompt(),
            messages=messages
        )

        assistant_message = response.content[0].text
        messages.append({"role": "assistant", "content": assistant_message})

        return assistant_message

    except ImportError:
        return "[Lỗi] Thiếu thư viện anthropic. Chạy: pip install anthropic"
    except Exception as e:
        return f"[Lỗi] {str(e)}"


def run_cli():
    """Chạy agent dưới dạng chatbot CLI đơn giản."""
    print("=" * 60)
    print("  Insurance Consultant - ZaloPay")
    print("  Gõ 'thoát' hoặc 'exit' để kết thúc")
    print("=" * 60)
    print()

    history = []

    # Lời chào mở đầu
    greeting = chat(
        "Hãy chào người dùng và giới thiệu ngắn gọn bạn có thể giúp gì về bảo hiểm ZaloPay.",
        []
    )
    print(f"Agent: {greeting}\n")

    while True:
        user_input = input("Bạn: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ["thoát", "exit", "quit"]:
            print("Agent: Cảm ơn bạn đã sử dụng dịch vụ tư vấn bảo hiểm ZaloPay. Chúc bạn một ngày tốt lành! 😊")
            break

        response = chat(user_input, history)
        print(f"\nAgent: {response}\n")


# ============================================================
# ENTRY POINT
# ============================================================
if __name__ == "__main__":
    run_cli()
