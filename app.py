PHI_MOI_GIO = 2000
SUC_CHUA = 3
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000}
bai_xe = [] # mỗi xe: {"bien_so": ..., "loai": ..., "gio_vao": ...}
def gui_xe(bien_so, loai, gio_vao):
    pass
def xem_bai_xe():
    for xe in bai_xe:
        print(
            f"Biển số: {xe['bien_so']} | Loại: {xe['loai']} | Giờ vào: {xe['gio_vao']}"
        )
    return SUC_CHUA - len(bai_xe)
def lay_xe(bien_so, gio_ra):
    pass
if __name__ == "__main__":
    print("Quản lý nhà gửi xe")