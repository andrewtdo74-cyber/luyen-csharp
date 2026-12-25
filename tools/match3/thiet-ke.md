<!-- Tab "Thiet ke" cua #u-match3. Moi "## " la mot muc. {{da}} {{quai}} {{khac}} la bang lay tu choi-match3/du-lieu.js. -->
## Game trong một phút
Người chơi đổi chỗ hai viên đá cạnh nhau trên bàn cờ 8×8. Xếp được từ 3 viên cùng loại thì chúng vỡ và tạo tác dụng: đánh quái, đỡ đòn, hồi máu, nạp mana, nhặt vàng. Sau vài lượt quái đánh trả một đòn. Hạ quái thì nâng cấp rồi sang màn kế, hết 5 màn là thắng.

:::note Đây là bản đề xuất
Tên dự án "Game Match-3 RPG" là điều duy nhất lịch lớp ghi rõ. Luật chơi, số liệu và cách chia script bên dưới do Claude soạn. Khi có đề của thầy thì đề của thầy được ưu tiên.
:::

**Vì sao chọn phạm vi này:** một bàn cờ, một kiểu trận đấu và 5 con quái khác nhau chỉ ở số liệu. Phần khó nằm ở bàn cờ, làm xong sớm thì phần còn lại là thêm dần.

## Vòng lặp của một lượt
:::fig Mỗi lượt đi qua các bước này. Mũi tên quay lại "Tìm khớp" là chỗ tạo ra combo.
{{hinh}}
:::

1. **Chờ người chơi.** Chỉ bước này mới nhận bấm.
2. **Đổi chỗ.** Không tạo được bộ ba thì đổi lại, không mất lượt.
3. **Tìm khớp.** Đánh dấu mọi ô thuộc dãy từ 3 viên cùng loại.
4. **Xóa.** Tính tác dụng theo số viên và combo.
5. **Rơi và điền.** Xong thì quay lại bước 3.
6. **Lượt quái.** Hết khớp mới tới đây. Khớp từ 4 viên thì được bỏ qua bước này một lần.

Muốn nhìn tận mắt, mở bản chơi thử, bấm nút hình con mắt rồi chọn **Từng bước**.

## Số liệu ban đầu
Đây là số bản chơi thử đang dùng. Cho máy tự chơi 300 ván mỗi kiểu: người đi bừa thắng cả 5 màn khoảng 1 trong 4 ván, người chơi thường khoảng một nửa, người tính kỹ gần 9 trong 10.

### Năm loại đá
{{da}}

### Năm con quái
{{quai}}

### Số liệu khác
{{khac}}

Đổi số ngay trong bản chơi thử ở mục **Chỉnh số liệu**, thấy vừa ý mới đưa vào Unity.

## Các script nên có
Mỗi script lo đúng một việc. Tên chỉ là gợi ý.

| Script | Lo việc gì | Không nên làm |
|---|---|---|
| `Board` | Mảng 8×8, tìm khớp, xóa, rơi, điền | Biết tới máu hay quái |
| `Gem` | Hình một viên đá và di chuyển tới ô được giao | Tự quyết định khi nào vỡ |
| `BoardInput` | Đọc cú bấm, báo cho Board hai ô cần đổi | Tự đổi chỗ đá |
| `BattleManager` | Giữ trạng thái trận, lượt của ai, thắng hay thua | Tìm khớp |
| `PlayerStats` | Máu, giáp, mana, vàng của người chơi | Vẽ thanh máu |
| `Enemy` | Máu quái, đếm lượt, đánh | Biết đá nào vừa vỡ |
| `EnemyData` | ScriptableObject: tên, hình, máu, sát thương | Giữ máu hiện tại |
| `BattleUI` | Vẽ thanh máu, chữ, nút | Tính sát thương |
| `SaveSystem` | Ghi và đọc tiến độ | Quyết định khi nào chơi lại |

:::key Dữ liệu trước, hình sau
Mảng trong `Board` là sự thật. Hình trên màn hình chỉ chạy theo mảng đó. Khi hai bên lệch nhau, sửa từ mảng.
:::

## Dùng lại được từ game zombie
Hai game là hai project riêng, nhưng kiến thức thì chung. Làm ở bên nào trước cũng giúp bên kia nhanh hơn.

| Đã hoặc sẽ làm ở ZombieTown | Dùng ở Match-3 |
|---|---|
| Lớp có máu và nhận sát thương | Máu quái và máu người chơi |
| GameManager chạy vòng Ngày, Đêm | Trạng thái của trận đấu |
| Wall báo tin khi mất máu | Bàn cờ báo tin khi khớp |
| Vũ khí và wave trong ScriptableObject | Quái và màn chơi |
| Tự lưu mỗi sáng | Lưu ở đầu mỗi màn |

## Nếu thiếu thời gian
Cắt từ trên xuống. Bốn dòng đầu bỏ đi thì game vẫn trọn vẹn.

1. Mọi việc ghi **Làm thêm**.
2. Bớt quái từ 5 còn 3 con.
3. Bớt chiêu từ 3 còn 1.
4. Động tác của quái: thay bằng phóng to, thu nhỏ và đổi màu.
5. Nâng cấp giữa hai màn. Chỉ cắt khi không còn cách nào, vì bỏ nó thì game mất nhiều chất RPG.

**Không cắt:** tìm khớp, rơi và điền, combo, thắng thua, bản build chạy trên máy khác.
