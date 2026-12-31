# desimplex-lab

Census kiểm chứng các tuyên bố định lượng trong abstract của
**DeSimplex: Uncertainty-Aware Runtime Assurance Architecture for
Learning-Enabled Autonomy** (Tao, Kim, Zeng, Ogawa, Che, Wang, Wang,
Hovakimyan — arXiv:2612.47515, nộp 30/12/2026).

Abstract tuyên bố, trên mô phỏng và phần cứng (ground navigation, aerial
navigation, contact-rich manipulation):

- Giảm tỉ lệ **va chạm hoặc can thiệp an toàn bay bên ngoài** từ **86–100%**
  so với learned policy đơn lẻ.
- **Mean completion time trên successful trials** ngắn hơn **12–51%** so với
  uncertainty-aware stack đơn lẻ.

Abstract không in: tỉ lệ tuyệt đối hai phía, số trial n, đầu khoảng nào ứng
domain/sim-hardware nào, giá trị prescribed collision-risk bound, success
rate, thời gian so với learned policy, va chạm so với stack, median hay CI.
Lab này không chạy hệ gốc; nó tính chính xác (bằng `Fraction`, thư viện
chuẩn thuần) những gì các con số trên cho phép và không cho phép kết luận.

## Phát hiện chính

1. **Giảm tương đối không neo baseline.** Giảm 86% từ baseline 1% chỉ là
   0,86 điểm phần trăm; từ 50% là 43 điểm. Policy yếu va chạm 50% giảm 86%
   còn 7% — vẫn tệ hơn một policy mạnh va chạm 5% không cần giám sát.
2. **Đầu 100% là 0 sự kiện quan sát được, không phải rủi ro 0.** Cận trên
   95% của tỉ lệ thật khi thấy 0/n: n=10 → 25,89%; n=30 → 9,50%;
   n=100 → 2,95%. n không được in, và giá trị risk bound được chứng minh
   cũng không nằm trong abstract.
3. **Khoảng [86, 100] chỉ chặn mean.** Với 3 domain × {sim, hardware} = 6 ô,
   mean giảm sự kiện chỉ biết nằm trong [88,33%; 97,67%]; mean cắt thời gian
   trong [18,50%; 44,50%]. Ô nào đạt đầu nào không được nói.
4. **Endpoint gộp "va chạm HOẶC can thiệp" có thể do can thiệp gánh.**
   Va chạm 10→10 không đổi, can thiệp 90→4: gộp giảm đúng 86%. Thậm chí
   va chạm tăng gấp đôi 5→10, can thiệp 95→4: gộp vẫn giảm 86%.
5. **Hai baseline khác nhau cho hai trục.** An toàn so với learned policy,
   tốc độ so với stack. Abstract không cho thời gian của DeSimplex so với
   learned policy, cũng không cho va chạm so với stack — nên không có một
   đối chứng duy nhất bị vượt trên cả hai trục trong abstract.
6. **Thời gian chỉ tính trên successful trials.** Cắt 51% (còn 49% thời
   gian, thông lượng ×2,041 nếu success 100%) vẫn có thể thua khi tính cả
   thất bại: T_s=49 với success 40% và T_f=100 cho 199/thành công, so với
   stack T_s=100, success 90% cho 111,1/thành công. Success rate không in.
7. **Cỡ mẫu cần thiết phụ thuộc baseline bị giấu.** Tách mức giảm tương đối
   86% ở z=1,96 cần n≈6,5/phía nếu baseline 50%, nhưng n≈291/phía nếu
   baseline 2%. Làm tròn nguyên: 86% nghĩa là [85,5; 86,5).

## Chạy

```bash
python3 -m unittest -v   # 13 test
python3 benchmark.py     # 6 bảng census
```

## English summary

A Fraction-exact census of the DeSimplex abstract (arXiv:2612.47515):
collisions-or-interventions down 86–100% vs the learned policy alone, mean
completion time on successful trials 12–51% shorter vs the uncertainty-aware
stack alone. The abstract reports no absolute rates, trial counts, per-domain
mapping, risk-bound value, success rates, or CIs. Key points: a 100% cut is
zero observed events (0/10 still allows a true rate up to 25.89% at 95%);
the composite endpoint can be carried entirely by fewer interventions while
collisions stay flat or double; safety and speed use different baselines, so
no single comparator is beaten on both axes in the abstract; and conditioning
time on success can reverse the ranking once failure rates are counted.
