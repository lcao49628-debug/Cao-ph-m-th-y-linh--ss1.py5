print("---CHÀO ĐÓN KHÁCH HÀNG ĐÃ ĐẾN KIOSK")
print ("---THU NHẬP DỮ LIỆU---")

print("VUI LÒNG ĐIỀN THÔNG TIN")

patient_name =input("Nhập họ và tên :")
code = input ("Nhập mã bệnh nhân:")
body_temperature = float(input ("Nhập nhiệt độ:"))
heart_rate = int(input ("Nhập nhịp tim:"))
weight = float (input ("Nhập cân nặng:"))

print("---PHIẾU KHÁM BỆNH ĐIỆN TỬ---")
print(f"Họ và tên:{patient_name} - Mã :{code} - Nhiệt độ:{body_temperature}độ C -Nhịp tim:{heart_rate} nhịp/ phút -Cân nặng :{weight}kg")

print(f"type:{type(body_temperature)}{type (heart_rate)}{type(weight)}")