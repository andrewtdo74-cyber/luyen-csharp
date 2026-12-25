<!-- Kich ban cua game, hien o tab "Kich ban" cua trang #u-game. Moi "## " la mot muc.
     Sua xong chay: python3 tools/build_game.py -->
## Câu chuyện

:::key Năm điểm đã chốt ngày 25/12
- **Người kẹt ở City:** Vy, em gái của Minh.
- **Đêm 10 thắng bằng cách:** giữ base 150 giây tới khi xe kéo xong rào, rồi lên xe.
- **Tới đêm 10 mà quest chưa xong:** chơi tiếp, mỗi đêm lặp lại bảng wave đêm 10 cho tới khi đủ đồ.
- **Ba lô của run cũ:** của một người lạ đến thị trấn trước Minh, cũng nghe đài của Vy.
- **Địa điểm thứ 11 của City:** Đài phát thanh, nơi Vy đang ở.
:::

Các con số trong sự kiện buổi sáng, đêm đặc biệt và survivor là mức khởi điểm, sẽ chỉnh khi chơi thử. Bảng wave, vũ khí và công trình của GDD v6 giữ nguyên.

Minh lái xe giao hàng, kẹt ở Small Town khi đường bị phong tỏa. Đêm đầu tiên, chiếc máy thu cũ trong gara bắt được đài City. Người đang nói là Vy, em gái Minh, một mình trong phòng phát thanh.

Vy không biết có ai nghe hay không. Minh nghe được mà không trả lời được, cho tới khi lấy được radio hai chiều ở Police Station. Nhờ vậy ba món đồ của questline Town 1 đều có lý do: pin để nghe trọn câu, xăng để đi, radio để trả lời.

Cả ba town xoay quanh một ý có sẵn trong luật tiếng ồn: **tiếng động cứu người, và tiếng động cũng gọi zombie tới.** Đêm cuối của mỗi town dùng lại đúng ý đó, nên chỉ cần code một lần.

| Town | Minh muốn gì | Questline | Đêm cuối |
| --- | --- | --- | --- |
| 1, Small Town | Trả lời được Vy rồi rời đi | Pin, 3 can xăng, radio, rời thị trấn (như GDD) | Đêm 10: xe nổ máy kéo rào |
| 2, Suburb | Qua cầu vào City | Bản đồ ở School, chìa khóa xe buýt ở Mall, 3 can xăng, rời Suburb | Đêm 12: xe buýt nổ máy chờ 22 người lên xe |
| 3, City | Tới được chỗ Vy | Tần số quân đội ở Military Base, linh kiện ăng-ten ở Hardware Store, 3 can xăng cho máy phát, vào Đài phát thanh | Đêm 14: đài phát hết công suất bản tin cuối |

Câu đầu tiên của Vy là “Ai còn nghe được thì khóa cửa lại”. Câu cuối cùng, ở đêm 14 của City, là “Ai còn nghe được thì mở cửa ra”.

### Phần nào làm ở milestone nào

Milestone 1 đến 4 không có thêm việc. Mỗi câu radio và mỗi sự kiện là một dòng dữ liệu trong ScriptableObject, như item và wave, nên viết thêm hay sửa chữ thì không đụng code.

| Milestone | Phần kịch bản |
| --- | --- |
| 5 | Đêm 10 nổ máy, 10 sự kiện buổi sáng đầu tiên |
| 6 | Bốn survivor có tên, sự kiện 11 đến 13 |
| 7 | Radio của Vy, nút Nổ máy và đoạn kết, ba lô của run cũ, sự kiện 14 và 15 |
| 8 | Đêm sương mù, mất điện và mưa, câu radio thay thế từ run thứ hai |
| 9 | Town 2, Town 3 và Boss trong đêm cuối |

## Town 1: mở đầu và radio

### Mở đầu

Ba màn chữ, bấm để qua, chỉ hiện ở run đầu tiên.

1. Minh giao chuyến hàng cuối ở một thị trấn không nhớ nổi tên. Lúc đang ký nhận, loa ngoài phố báo phong tỏa đường.
2. Ba ngày sau, loa ngừng. Một chiếc xe tải lật ngang cuối phố. Người trèo qua được. Xe thì không.
3. Xe của Minh cạn xăng, ắc quy yếu. Trong gara chỉ có một cái máy thu cũ, vạch pin đã chạm mức đỏ.

Ba màn này giải thích luôn hai điều có sẵn trong GDD: vì sao phía trái base bị chặn, và vì sao Minh cần pin với xăng.

### Radio từng đêm

Mỗi câu hiện lúc bắt đầu hoàng hôn và không dừng game. Câu dài nhất 27 tiếng, để đọc kịp trong 10 giây chạy về vị trí. Phần đối đáp hiện tiếp theo, khi đợt đầu còn ở xa. Ban ngày đọc lại được ở máy thu trong base.

Câu của Vy báo trước thứ sẽ tới trong đêm, khớp bảng wave. Trong truyện, người nghe đài dọc đường cao tốc gọi về báo cho Vy.

| Đêm | Báo trước | Nghe trọn (đã có pin) | Chưa có pin | Thêm khi có radio hai chiều |
| --- | --- | --- | --- | --- |
| 1 | Walker | Đây là đài City, tôi là Vy. Ai còn nghe được thì khóa cửa lại. Anh Minh, nếu anh nghe thấy, em vẫn ở đài. | Nghe trọn, đây là chút pin cuối | |
| 2 | Dùng dao ở wall | Chúng đi chậm, nhưng không biết mệt. Con nào đã bám vào tường thì dùng dao. Để dành đạn. | ...không biết mệt... dùng dao... để dành... | |
| 3 | Runner, sống sót 90 giây | Có người báo: vài con biết chạy. Con nào lao lên trước thì hạ trước. Cầm cự một lúc là chúng rút. | ...biết chạy... hạ trước... | Minh: Anh thấy chúng rồi. Vy: Đừng đếm. Bắn đi. |
| 4 | Cốt truyện | Hôm nay có người gọi về đài, nói được nửa câu thì im. Đang trốn thì đừng lên tiếng. Cứ nghe thôi. | ...nửa câu thì im... đừng lên tiếng... | Minh: Anh nghe đây. Em cũng nói ít thôi. |
| 5 | Tank | Có một con rất to, đập thủng cả cửa cuốn. Đừng chờ nó tới tường. Bắn từ lúc còn xa. | ...rất to... đừng chờ... còn xa... | Vy: Anh còn tường không? Minh: Còn. Chắc là còn. |
| 6 | Sống sót 120 giây | Đêm nay chúng đi rải rác, không dứt. Không cần giết hết. Giữ được tới lúc chúng bỏ đi là đủ. | ...không cần giết hết... giữ... | Vy: Xong đêm nay bấm máy một tiếng. Không cần nói gì. |
| 7 | Tiếng động, chuẩn bị cho đêm 10 | Tôi để ý rồi: cứ lên sóng là dưới chân đài lại đông thêm. Chúng tới vì tiếng động. Ai có máy nổ thì nhớ điều đó. | ...tiếng động... nhớ điều đó... | Minh: Vậy em tắt đài đi. Vy: Còn người đang nghe mà. |
| 8 | Hai Tank | Phía đó có hai con to, đi cách nhau một quãng. Hạ xong con đầu thì nạp đạn ngay, đừng mừng vội. | ...hai con to... nạp đạn ngay... | Minh: Anh còn đủ đạn. Vy: Anh nói dối dở lắm. |
| 9 | Đợt Runner cuối đêm | Đêm nay đông hơn mọi đêm. Đám chạy nhanh hay tới sau cùng. Đừng bỏ vị trí sớm. | ...đông hơn... tới sau cùng... | Minh: Tối mai anh nổ máy. Vy: Em sẽ thức. |
| 10, nổ máy | Cả thị trấn kéo tới | Nổ máy là cả thị trấn nghe thấy. Cứ để chúng tới. Rào mở thì lên xe ngay, đừng ngoái lại. Em chờ anh. | Không xảy ra, quest chưa xong | Minh: Giữ máy nhé. Vy: Em có đi đâu đâu. |
| 10 trở đi, quest chưa xong | Như đêm 10 | Đài vẫn còn đây. Nếu đêm nay chưa đi được thì giữ lấy chỗ đang đứng. Tối mai tôi lại lên sóng. | ...vẫn còn đây... giữ lấy... | |

Khi Spitter “Vũng axit” vào game (milestone 9), sáng ngày 7 máy thu có thêm một câu của Vy: “Có loại phun axit. Đừng đứng yên một chỗ quá lâu.”

### Cuộc gọi đầu tiên

Hiện vào buổi sáng ngay sau hôm lấy được radio ở Police Station. Buổi sáng không có đồng hồ, nên người chơi đọc thong thả.

- **Minh:** Đài City, có ai nghe không?
- (Tiếng rè. Ba giây.)
- **Vy:** Có. Ai đó? Bạn ở đâu?
- **Minh:** Vy. Anh đây.
- (Im lặng.)
- **Vy:** Anh nói gì đi. Nói gì cũng được.
- **Minh:** Anh nghe em từ đêm đầu. Đêm nào cũng nghe.
- **Vy:** Em tưởng em nói một mình.
- **Minh:** Xe đủ xăng rồi. Anh tới chỗ em.
- **Vy:** Đường lớn vào City tắc cứng. Anh phải vòng qua Suburb. Mà dưới chân đài đông lắm. Tới gần thì đừng bấm còi.

### Từ run thứ hai

Đêm 1 tới 3 là phần người chơi nghe lại nhiều nhất, nên mỗi đêm có thêm hai câu để rút ngẫu nhiên. Các câu này vẫn báo đúng thứ sắp tới.

| Đêm | Câu thay thế 1 | Câu thay thế 2 |
| --- | --- | --- |
| 1 | Đài City đây, vẫn là Vy. Ai mới bắt được sóng thì tìm chỗ nào có cửa, rồi tìm pin cho máy. | Vy đây. Hôm qua có năm người trả lời, hôm nay còn ba. Ai đang nghe thì khóa cửa lại. |
| 2 | Súng nổ là có tiếng, dao thì không. Đêm nay chúng còn chậm, cứ để chúng tới sát tường. | Tường gỗ chịu được lâu hơn bạn nghĩ. Đừng bắn hết băng đạn vào một con. |
| 3 | Nghe tiếng chân dồn dập thì đừng nhìn con đi chậm nữa. Con chạy mới là con tới trước. | Đêm nay chỉ cần trụ lại. Một phút rưỡi thôi, rồi chúng sẽ rút. |

## Town 1: đêm 10 và đoạn kết

Xe đủ xăng, nhưng phải dùng tời của xe kéo chiếc xe tải lật sang bên. Máy nổ to, cả thị trấn nghe thấy. Minh giữ base tới khi rào mở, rồi chạy về xe.

:::fig Đêm 10 theo giây. Các đợt giữ nguyên bảng wave của GDD. Vạch ở hàng Tank là quãng đi từ mép phải tới tường, Tank cuối tới tường khoảng 8 giây trước khi rào mở.
<svg viewBox="0 0 640 236" role="img" aria-label="Trong 150 giây kéo rào có năm đợt Walker và Runner ở giây 0, 29, 60, 93, 129 và ba Tank ở giây 24, 88, 124" font-family="inherit" font-size="13" fill="currentColor">
<g stroke="var(--line)"><path d="M120 30V206M220 30V206M320 30V206M420 30V206M520 30V206M620 30V206"/></g>
<g text-anchor="middle" fill="var(--muted)"><text x="120" y="20">0</text><text x="220" y="20">30</text><text x="320" y="20">60</text><text x="420" y="20">90</text><text x="520" y="20">120</text><text x="612" y="20">150 giây</text></g>
<text x="0" y="57">Kéo rào</text><rect x="120" y="42" width="500" height="22" rx="4" fill="var(--c-teal)" opacity=".25"/><path d="M120 46a4 4 0 0 1 4-4H570V64H124a4 4 0 0 1-4-4Z" fill="var(--c-teal)" opacity=".45"/><path d="M570 38V68" stroke="var(--c-teal)" stroke-width="2"/><text x="562" y="57" text-anchor="end">90%: dừng nếu Boss còn sống</text>
<text x="0" y="105">Walker, Runner</text><g fill="var(--accent)"><circle cx="120" cy="100" r="6"/><circle cx="216.7" cy="100" r="6"/><circle cx="320" cy="100" r="6"/><circle cx="430" cy="100" r="6"/><circle cx="550" cy="100" r="6"/></g><g><text x="131" y="105">6R 6W</text><text x="227" y="105">8W</text><text x="331" y="105">8R 4W</text><text x="441" y="105">7W</text><text x="561" y="105">4R 4W</text></g>
<text x="0" y="149">Tank</text><g stroke="var(--c-red)" stroke-width="6" stroke-linecap="round"><path d="M200 144H258.3M413.3 144H471.7M533.3 144H591.7"/></g>
<text x="0" y="193">Ở chỗ xe</text><g fill="var(--c-orange)"><circle cx="120" cy="188" r="6"/><circle cx="453.3" cy="188" r="6"/><circle cx="620" cy="188" r="6"/></g><text x="131" y="193">Nổ máy</text><text x="442" y="193" text-anchor="end">Máy khựng (làm thêm)</text><text x="609" y="193" text-anchor="end">Lên xe, bấm E</text>
<text x="120" y="230" fill="var(--muted)">W là Walker, R là Runner</text>
</svg>
:::

1. Từ ngày 10, khi đủ ba bước quest, nút “Kết thúc ngày” có thêm lựa chọn **Nổ máy**.
2. Thanh kéo rào chạy từ 0 tới 100% trong 150 giây. Các đợt zombie giữ đúng bảng đêm 10 của GDD.
3. Thanh đầy thì xe sáng đèn. Chạy tới xe, bấm E là thắng, dù zombie vẫn còn.
4. Quest chưa xong thì đêm 10 là một đêm giết hết như GDD. Các đêm sau lặp lại bảng này cho tới khi nổ máy được.
5. Khi có Boss (milestone 9), Boss “Đồ tể” thay ba Tank và vào ở giây 124. Thanh dừng ở 90% cho tới khi Boss chết, nên vẫn phải hạ nó. Lúc Boss lùi lấy đà lần đầu, Minh nói: “Nó lùi rồi. Nó sắp húc.”

**Làm thêm nếu còn sức:** giây 100 máy khựng, thanh đứng yên. Phải bỏ tường, chạy về xe và giữ E 3 giây để đề lại.

| Giây | Trên màn hình | Lời |
| --- | --- | --- |
| 0 | Máy đề ba lần mới nổ, dây tời căng | Minh: Nào. Một lần thôi. |
| 60 | Đèn xe rọi rõ đám đông ở cuối phố | Vy: Em nghe được cả tiếng máy. |
| 100 | Máy khựng, đèn xe tắt | Minh: Đừng. Đừng là lúc này. |
| 150 | Xe tải đổ sang bên, đường mở | Vy: Đi đi anh! |

:::note Độ khó không đổi so với giết hết
Máy chơi thử 200 lần cho mỗi mức đạn trên bản chơi thử Town 1, với 1 wall gỗ và không trap. Có 140 viên 9mm thì cả hai cách đều thua, có 180 viên thì cả hai đều qua. Bản mô phỏng chưa tính quãng chạy về xe và lúc máy khựng.
:::

### Đoạn kết

Xe trườn qua khe rào. Trong gương, thị trấn tắt dần từng ngọn đèn.

- **Vy:** Anh tới đâu rồi?
- **Minh:** Vừa ra khỏi thị trấn.
- **Vy:** Vậy em nói tiếp nhé. Cho anh đỡ buồn ngủ.

### Khi chết

Màn hình tối, tiếng rè, rồi một câu của Vy. Rút ngẫu nhiên một trong ba.

- Đài City đây. Ai vừa tới thì khóa cửa lại.
- Tôi vẫn ở đây. Ai nghe được thì giữ lấy chỗ của mình.
- Đêm nay thiếu một tiếng bấm máy. (Chỉ dùng khi đã có radio hai chiều.)

## Sự kiện buổi sáng

Từ ngày 2, mỗi sáng có một sự kiện: một đoạn chữ và hai nút. Một run Town 1 gặp 8 tới 9 trong 15 sự kiện, nên hai run khó giống nhau.

- Rút theo seed của run, không lặp lại trong cùng một run.
- Nút nào thiếu đồ hoặc thiếu AP thì khóa, giống các nút ban ngày.
- Mỗi lựa chọn hơn thua nhau khoảng 1 AP hoặc 12 viên 9mm, bằng phần thưởng tối thiểu của một đêm.
- “Thêm 3 Walker” tốn khoảng 9 viên pistol để hạ. Trong máy chơi thử, wall mất thêm nhiều nhất khoảng 40 HP.
- Sáng có cuộc gọi đầu tiên với Vy thì không có sự kiện.

**Làm trước số 3, 4, 5, 6 và 9.** Năm cái này chỉ cần cộng trừ đồ trong kho, AP, máu, và thêm Walker vào đợt đầu.

### Milestone 5: mười sự kiện đầu

| Số | Chữ trên màn hình | Nút thứ nhất | Nút thứ hai |
| --- | --- | --- | --- |
| 1 | **Người gõ cửa.** Có người gõ cửa gara, xin chút gì ăn. Anh ta đứng một mình, hai tay để trần. | **Cho 1 thức ăn.** Sáng mai có 2 kim loại đặt trước cửa. | **Không mở.** Một nửa khả năng đêm đó ván tường bị gỡ, wall vào đêm thiếu 50 HP. |
| 2 | **Hai mẹ con.** Người mẹ không xin gì cho mình. Đứa nhỏ sốt, tay quấn giẻ. | **Đưa 1 băng gạc.** Không nhận lại gì. Tên họ có trong đoạn kết ở City. | **Lắc đầu.** Không mất gì. |
| 3 | **Ông già đổi hàng.** Ông đẩy một chiếc xe kéo. “Đạn đổi đồ ăn. Sòng phẳng.” | **Đổi 2 thức ăn.** Nhận 12 viên 9mm. | **Không đổi.** Không có gì xảy ra. |
| 4 | **Còi báo động.** Một chiếc xe ngoài phố hú còi từ rạng sáng. Chưa có ai tắt. | **Ra tắt (1 AP).** Nhặt được 6 viên 9mm trong hộc xe. | **Kệ nó.** Đợt đầu đêm nay thêm 3 Walker. |
| 5 | **Biển hiệu rơi.** Gió đêm quật rơi tấm biển sắt của tiệm bên. | **Kéo về (1 AP).** Nhận 2 kim loại. | **Để đó.** Không có gì xảy ra. |
| 6 | **Cái xác ngoài tường.** Ba lô còn đeo trên lưng. Hình như ngón tay vừa động đậy. | **Ra lục luôn.** Nhận 12 viên 9mm. Một nửa khả năng nó chưa chết hẳn, mất thêm 10 HP. | **Bắn một phát cho chắc.** Tốn 1 viên, nhận 12 viên. Tiếng súng gọi thêm 3 Walker vào đợt đầu đêm nay. |
| 7 | **Chó hoang.** Ba con chó gầy trơ xương đứng nhìn từ bên kia đường. | **Ném 1 thức ăn.** Tối nay chó sủa báo trước, hoàng hôn dài 20 giây thay vì 10. | **Đuổi đi.** Không có gì xảy ra. |
| 8 | **Cái loa ngoài phố.** Dây loa vẫn còn điện. Bật lên là cả khu nghe thấy. | **Bật loa ở đầu phố (1 AP).** Hôm nay phố không còn Walker lang thang. Đợt đầu đêm nay thêm 3 Walker. | **Cắt dây.** Nhận 1 kim loại. |
| 9 | **Sáng lạnh.** Sương muối đóng trắng nòng súng. Tay cứng đờ. | **Đốt 2 gỗ.** Hồi 10 HP. | **Chịu lạnh.** Mất 10 HP. |
| 10 | **Dấu chân nhỏ.** Kho hụt 1 thức ăn. Dấu chân như của trẻ con dẫn ra hẻm. | **Để thêm 1 thức ăn.** Sáng mai có mẩu giấy vẽ chỗ giấu đồ: container hiếm ở lần loot kế tiếp mở nhanh như thường. | **Đóng kín khe (2 đinh).** Không mất thêm gì. |

### Milestone 6: khi đã có survivor

| Số | Chữ trên màn hình | Nút thứ nhất | Nút thứ hai |
| --- | --- | --- | --- |
| 11 | **Vết máu.** Cô gái xin vào nghỉ một đêm, giấu tay sau lưng. Bạn vẫn kịp thấy máu. | **Cho vào.** Một nửa khả năng cô chỉ bị xước, sáng mai để lại 1 medkit. Nếu không, giữa đêm một Runner xuất hiện bên trong base. | **Không mở.** Sáng mai ngoài cửa có 1 băng gạc còn nguyên. |
| 12 | **Bữa ăn chung.** Cả nhóm thức trắng đêm qua. Có người đề nghị nấu một bữa tử tế. (Cần ít nhất 1 survivor.) | **Nấu (2 thức ăn).** Sáng mai mỗi survivor mang về thêm 5 viên 9mm. | **Để dành.** Không có gì xảy ra. |
| 13 | **Tranh khẩu súng.** Hai người cùng đòi cầm khẩu shotgun. Không ai chịu buông. (Cần 2 survivor và 1 shotgun.) | **Đứng ra phân xử (1 AP).** Không sao cả. | **Để họ tự xử.** Đêm nay một người không ra chốt. |

### Milestone 7: gắn với cốt truyện

| Số | Chữ trên màn hình | Nút thứ nhất | Nút thứ hai |
| --- | --- | --- | --- |
| 14 | **Kiện hàng chưa giao.** Trong thùng xe còn một kiện. Người nhận ở Suburb, đã trả tiền. | **Mở ra.** Nhận 1 medkit. | **Giữ nguyên.** Ở Town 2, giao tận tay thì nhận 30 viên 9mm và 1 medkit. |
| 15 | **Giọng lạ trên sóng.** “Nhóm tôi có trẻ nhỏ, hôm nay qua cây xăng. Xin đừng bắn.” (Cần pin.) | **Nhường họ.** Hôm nay không vào Gas Station được. Sáng mai có 1 can xăng trước cửa, hoặc 12 viên 9mm nếu đã đủ xăng. | **Cứ tới.** Gas Station hôm nay có thêm 2 zombie bám theo họ. |

## Đêm đặc biệt

Mỗi run có 2 đêm đặc biệt, rút từ đêm 4, 6, 7, 8 và 9. Đêm 1 đến 3 và đêm 5 để người chơi làm quen quái mới, đêm 10 đã có cao trào riêng. Số lượng zombie giữ nguyên bảng wave.

Luôn báo từ buổi sáng, để người chơi còn cả ngày chuẩn bị.

| Đêm | Chữ hiện buổi sáng | Luật | Cách đối phó |
| --- | --- | --- | --- |
| Sương mù | Sương dày từ sáng. Đầu phố chỉ còn là một vệt xám. | Tầm nhìn 10 unit thay vì 12. Đèn pin không giúp được. | Đặt trap, sửa đầy wall |
| Mất điện | Cả khu vừa tắt điện. Tối nay đèn đường sẽ không sáng. | Tầm nhìn 10 unit. Có đèn pin thì trở lại 12 unit ở phía đang quay mặt, tốn 1 pin. | Đi Supermarket tìm pin |
| Mưa | Mưa từ sáng. Mái tôn át hết mọi tiếng khác. | Ban ngày, tiếng súng chỉ vang xa một nửa. Ban đêm, tầm nhìn 11 unit; từ Town 2, Fire trap không cháy. | Tranh thủ vào Gun Store hoặc Police Station |

**Mưa có lợi vào ban ngày.** Ban đêm zombie tới theo wave, nên tiếng súng nhỏ đi lúc đó không thay đổi gì.

:::note Vì sao là 10 unit
Máy chơi thử 60 lần mỗi đêm với 1 wall gỗ và đủ đạn. Ở đêm 6 tới 9, người chơi trung bình mất máu wall gấp 2 tới 3 lần bình thường. Từ đêm 7 wall thường sập, nhưng vẫn qua đêm trong ít nhất 97% lần thử. Xuống 9 unit thì wall mất gấp 3 tới hơn 4 lần, quá nặng.
:::

## Survivor có tên

Town 1 có bốn người, mỗi run gặp tối đa hai. Mỗi người thuộc về một địa điểm, nên người chơi có lý do quay lại tìm người còn thiếu.

| Tên | Gặp ở | Điểm mạnh | Điểm yếu |
| --- | --- | --- | --- |
| Hà, y tá | Hospital | Băng gạc và medkit hồi thêm 50% | Mỗi sáng mang về 5 viên 9mm thay vì 10 |
| Ông Tư, thợ mộc | Hardware Store | Mỗi AP sửa wall được 150 HP thay vì 100 | Không mang đạn về |
| Khải, bảo vệ ca đêm | Police Station | Mỗi sáng mang về 15 viên 9mm thay vì 10 | Ăn 2 phần |
| Diễm, thu ngân | Supermarket | Không tốn phần ăn | Ngừng bắn khi Tank còn trên màn hình |

Mức 10 viên mỗi sáng, máu, tốc độ bắn, tỉ lệ gặp và chuyện thiếu thức ăn lấy theo luật survivor “Biết nhặt đạn” đã chọn. Khi trúng lượt gặp ở nơi không có ai thuộc về, game chọn một người chưa gặp.

| Tên | Lúc được cứu | Lúc ra chốt | Sáng sau khi mất |
| --- | --- | --- | --- |
| Hà | Tôi còn đi được. Lấy giúp tôi cái túi kia đã. | Đừng để tôi phải khâu cho anh lần nữa. | Trong túi cứu thương của Hà, băng gạc được cuộn sẵn từng cuộn một. |
| Ông Tư | Tường nhà cậu ai đóng đấy? Nghiêng hết cả rồi. | Ván này tôi đóng. Nó không gãy đâu. | Cây búa của ông Tư vẫn ở chỗ ông hay ngồi. Không ai dọn. |
| Khải | Tôi trực ca đêm mười năm rồi. Thêm một đêm nữa cũng được. | Cậu cứ lo phía trước. Tôi canh. | Đèn ở chốt của Khải vẫn bật. Trước giờ Khải chưa quên tắt lần nào. |
| Diễm | Khoan bắn! Tôi làm ở quầy số ba! | Con to kia là của anh đấy nhé. | Sổ ghi nợ của Diễm còn trang cuối: “Minh, hai gói mì, chưa trả.” |

Người đã mất để lại một món đồ trong base tới hết run: túi cứu thương, cây búa, cái đèn, cuốn sổ. Người còn sống thì lên xe cùng Minh sang town sau.

## Ba lô của run cũ

Thua một run thì run sau, ở cùng town, có một ba lô nằm trong một địa điểm gần base. Trong đó có một món đồ của run cũ và một trang ghi chép.

- Ba lô nằm ở một địa điểm slot 1 hoặc 2 và biến mất sau ngày 3.
- Mở ra thấy ba món rút từ kho của run vừa thua, chỉ được lấy một. Đạn tính 12 viên là một món.
- Chỉ nhớ run gần nhất.
- Chủ ba lô là một người đến thị trấn trước Minh. Nhờ vậy Minh vẫn là một người duy nhất, và câu chuyện không phải giải thích vì sao anh sống lại.

Trang ghi chép viết theo cách run cũ kết thúc, nên cũng là một lời khuyên. Game chỉ cần nhớ số đêm và thứ đã hạ người chơi.

| Run cũ kết thúc vì | Trang ghi chép |
| --- | --- |
| Walker | Đêm {đêm}. Chúng không nhanh. Tôi chỉ hết đạn trước khi chúng hết người. |
| Runner | Đêm {đêm}. Tôi mải bắn con to, không thấy đám chạy tới. |
| Tank | Đêm {đêm}. Nó chỉ cần mười giây với bức tường. |
| Hết đạn | Đêm {đêm}. Tôi còn đúng con dao. Đáng ra phải để dành từ mấy đêm trước. |
| Chết khi đi loot | Ngày {đêm}. Tôi tiếc cái túi. Đáng ra phải chạy. |
| Đêm nổ máy | Rào gần đổ rồi. Tôi nghe được cả tiếng đài. Nhớ sửa tường trước khi nổ máy. |

Câu cuối của trang nào cũng giống nhau: “Ai nhặt được thì nhắn với cô ở đài City là vẫn có người nghe.”

Mười giây của Tank là con số thật: 20 HP mỗi giây lên wall gỗ 200 HP.

## Town 2: Suburb

Town 2 có 12 đêm, thuộc milestone 9. Lời thoại chưa báo trước quái, vì GDD chưa có bảng wave cho Town 2 và 3. Quest chưa xong thì đêm cuối lặp lại, giống Town 1.

**Mở đầu.** Xe giao hàng chết máy cách cầu hai cây số. Rào bê tông chặn ngang cầu. Bên kia đường là một trường học, cửa sổ nào cũng có ánh nến.

**Chuyện chính.** Hai mươi ba người đang sống trong trường vì đã nghe lời Vy. Tối nào họ cũng gọi về đài và đọc tên mình. Minh bắt đầu hiểu Vy không chỉ nói cho một mình anh nghe. Giữa chừng đài im hai đêm. Khi Vy trở lại, Minh xin Vy tắt đài để zombie đừng kéo tới, và Vy từ chối.

### Questline

1. Tìm bản đồ đường lên cầu ở School.
2. Lấy chìa khóa xe buýt trường ở phòng bảo vệ của Mall. Chỉ xe buýt đủ nặng để húc rào bê tông.
3. Gom 3 can xăng ở Gas Station.
4. Rời Suburb trong đêm 12.

**Đêm 12.** Xe buýt nổ máy chờ. Thanh đêm cuối đếm số người trong trường đã lên xe, từ 0 tới 22. Đủ người thì Minh lên sau cùng.

### Radio từng đêm

| Đêm | Radio |
| --- | --- |
| 1 | Vy: Anh ra khỏi thị trấn rồi à? Ở Suburb có người nghe đài. Thấy cửa sổ nào thắp nến thì đừng bắn. |
| 2 | Vy: Hai mươi ba người ở trường học. Tối nào họ cũng gọi về, lần lượt từng người đọc tên mình. |
| 3 | Vy: Hôm nay chỉ có hai mươi hai cái tên. |
| 4 | Vy: Em chỉ nói trường học có tường cao. Vậy mà họ tin em, họ tới đó thật. |
| 5 | Vy: Dưới chân đài chật kín rồi. Đêm nay em nói nhỏ thôi, anh vặn to lên nhé. |
| 6 | (Chỉ có tiếng rè.) |
| 7 | Minh: Vy? Bấm máy một tiếng thôi cũng được. (Tiếng rè.) |
| 8 | Vy: Em đây. Máy phát hỏng, em sửa xong rồi. Tay hơi đau, không sao. |
| 9 | Minh: Lần này anh nói thật. Tắt đài đi. Vy: Em cũng nói thật. Không. |
| 10 | Vy: Hai mươi hai người ở đó còn sống vì tối nào cũng có người nghe họ đọc tên. Anh bảo em tắt đi à? |
| 11 | Minh: Anh sẽ chở hết họ theo. Vy: Vậy thì em phải dọn phòng đã. |
| 12 | Vy: Đừng dừng xe trên cầu. Nghe thấy gì cũng đừng dừng. |

**Kết Town 2.** Hai mươi hai người ngồi kín xe, không ai nói. Qua giữa cầu, một đứa bé đọc tên mình, như mọi tối. Rồi tới người ngồi bên cạnh.

Người nhận kiện hàng ở sự kiện 14 là một trong hai mươi hai người này.

## Town 3: City

Town 3 có 14 đêm, thuộc milestone 9.

**Mở đầu.** Từ base nhìn thấy cột ăng-ten của đài, cách bốn dãy phố. Cả bốn dãy phố đều kín zombie. Hai mươi hai người ở trường học đã xuống xe từ đầu City để đi tìm người nhà, mỗi người mang theo một cái máy thu.

**Chuyện chính.** Quân đội có một chuyến đón người ở cảng, nhưng chỉ báo trên tần số riêng. Người dân không ai biết. Muốn cả ba thị trấn nghe thấy thì đài phải phát hết công suất trong một đêm, và cả City sẽ kéo tới.

### Questline

1. Tìm tần số quân đội ở Military Base.
2. Lấy linh kiện ăng-ten ở Hardware Store.
3. Gom 3 can xăng ở Gas Station cho máy phát của đài.
4. Vào Đài phát thanh gặp Vy, rồi chọn cách kết thúc trước đêm 14.

### Radio từng đêm

| Đêm | Radio |
| --- | --- |
| 1 | Vy: Anh nhìn thấy ăng-ten chưa? Cái đèn đỏ trên đỉnh là em bật đấy. |
| 2 | Vy: Có một tần số lạ, suốt ngày chỉ đọc số. Em nghĩ là quân đội. |
| 3 | Vy: Em nghe được tiếng súng của anh rồi. Không phải qua máy. Nghe thật. |
| 4 | Vy: Đừng đi thẳng tới đây. Có người thử rồi. |
| 5 | Minh: Em ăn gì chưa? Vy: Máy bán hàng tự động còn hai ngăn. |
| 6 | Vy: Nếu đúng là chuyến đón thì chỉ có lính biết. Ngoài kia còn bao nhiêu người đang nghe đài mình? |
| 7 | Minh: Đón em xong mình đi luôn nhé? Vy: Tối mai anh hỏi lại em câu đó đi. |
| 8 | Vy: Hôm nay em đọc lại tên tất cả những người từng gọi về. Mất bốn mươi phút. |
| 9 | Vy: Ăng-ten hỏng một nửa. Sửa được thì cả ba thị trấn đều nghe thấy. |
| 10 | Minh: Phát to vậy thì chúng kéo tới hết. Vy: Thì anh đứng ngoài cửa, em đứng trong này. |
| 11 | Vy: Em soạn xong bản tin rồi. Có mười hai câu. Bỏ câu nào cũng thấy thiếu. |
| 12 | Minh: Ba mẹ mà biết thì mắng cả hai. Vy: Mắng anh thôi. |
| 13 | Vy: Tối mai em mở cửa sau. Gõ ba tiếng, nghỉ, rồi gõ hai tiếng. |
| 14 | Vy: Đây là đài City, tôi là Vy. Đây là bản tin cuối. Ai còn nghe được thì mở cửa ra. |

### Hai cách kết thúc

Sáng ngày 14 có một sự kiện hai nút. Cả hai đều tính là thắng game.

| | Phát bản tin | Đưa Vy đi ngay |
| --- | --- | --- |
| Đêm 14 | Đủ các đợt, thanh đêm cuối là phần bản tin đã phát | Chỉ nửa số đợt, Vy lên xe rồi đi |
| Cảnh cuối | Cảng, sáu giờ sáng. Không ai nghĩ sẽ đông tới vậy. | Hai anh em lên thuyền khi trời chưa sáng. Vy vẫn đeo tai nghe, dù không còn gì để nghe. |
| Danh sách tên | Hiện tên tất cả những người Minh đã giúp: survivor còn sống, hai mẹ con, nhóm ở cây xăng, 22 người ở trường học | Chỉ có Minh, Vy và survivor còn sống |

Danh sách tên là nơi các lựa chọn buổi sáng được trả lại. Sự kiện 2 không cho món đồ nào, nhưng tới đây người chơi mới biết hai mẹ con còn sống.
