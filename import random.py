import random
import math

def mo_phong_rut_tat(so_luong_rut):
    """
    Mô phỏng việc rút tất từ ngăn kéo và kiểm tra có đôi tất cùng màu hay không.
    Ngăn kéo có: 5 đôi tất đen (10 chiếc), 5 đôi tất trắng (10 chiếc).
    """
    tat_trong_ngan_keo = ['đen'] * 10 + ['trắng'] * 10 + ['xám'] * 6

    # Trộn ngẫu nhiên các chiếc tất
    random.shuffle(tat_trong_ngan_keo)

    # Rút ra số lượng tất yêu cầu
    tat_da_rut = tat_trong_ngan_keo[:so_luong_rut]

    # Đếm số lượng tất đen và trắng đã rút được
    dem_den = tat_da_rut.count('đen')
    dem_trang = tat_da_rut.count('trắng')
    dem_xam = tat_da_rut.count('xám')

    print(f"Bạn đã rút ra: {tat_da_rut}")
    print(f"Số tất đen: {dem_den}, Số tất trắng: {dem_trang}, Số tất xám : {dem_xam}")

    # Kiểm tra xem có đôi tất cùng màu hay không (ít nhất 2 chiếc cùng màu)
    if dem_den >= 2 or dem_trang >= 2 or dem_xam >= 2:
        print("=> CHẮC CHẮN CÓ MỘT ĐÔI TẤT CÙNG MÀU (theo Nguyên lý Dirichlet)!")
        return True
    else:
        print("=> CHƯA CHẮC CHẮN có đôi tất cùng màu.")
        return False

print("--- Mô phỏng rút 2 chiếc tất ---")
mo_phong_rut_tat(2) # Thử chạy vài lần để thấy kết quả có thể chưa chắc chắn

print("\n--- Mô phỏng rút 3 chiếc tất ---")
mo_phong_rut_tat(3) # Thử chạy vài lần, bạn sẽ thấy kết quả luôn là "CHẮC CHẮN CÓ MỘT ĐÔI"
mo_phong_rut_tat(3)
mo_phong_rut_tat(3)


def ap_dung_dirichlet_tong_quat(n, m, mo_ta=""):
    """
    Tính toán giá trị ceil(n/m) theo nguyên lý Dirichlet.
    n: số đối tượng (chim, học sinh, kẹo, bóng...)
    m: số chuồng (ngày, túi, màu...)
    mo_ta: mô tả tình huống
    """
    if m <= 0:
        return "Số chuồng phải lớn hơn 0."

    ket_qua = math.ceil(n / m)
    print(f"{mo_ta}")
    print(f"-> Có {n} đối tượng và {m} chuồng.")
    print(f"-> Theo nguyên lý Dirichlet: ít nhất có một 'chuồng' chứa {ket_qua} đối tượng.\n")
    return ket_qua

# (a) 400 học sinh - 365 ngày sinh
ap_dung_dirichlet_tong_quat(400, 365, "Bài toán 1: 400 học sinh, 365 ngày sinh.")

# (b) 200 kẹo - 3 túi
ap_dung_dirichlet_tong_quat(200, 3, "Bài toán 2: 200 chiếc kẹo, 3 túi.")

# (c) Bóng nhiều màu (bài toán ngược)
def bai_toan_bong(n_bong, m_mau, so_luong_can):
    """
    Bài toán ngược: phải lấy ít nhất bao nhiêu quả bóng để chắc chắn có so_luong_can quả cùng màu.
    """
    # Giả sử tránh tối đa thì mỗi màu chỉ có (so_luong_can - 1) quả
    max_tranh = (so_luong_can - 1) * m_mau
    dap_an = max_tranh + 1
    print(f"Bài toán 3: {n_bong} quả bóng, {m_mau} màu.")
    print(f"-> Để tránh có {so_luong_can} quả cùng màu, tối đa lấy {max_tranh} quả.")
    print(f"-> Do đó, phải lấy ít nhất {dap_an} quả để chắc chắn có {so_luong_can} quả cùng màu.\n")
    return dap_an

bai_toan_bong(100, 5, 20)