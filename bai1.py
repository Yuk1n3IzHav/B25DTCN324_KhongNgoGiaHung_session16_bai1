# Vì str là imutable nên khi sử dụng hàm strip() hay title() nó không đổi chuỗi gốc mà trả về chuỗi mới
# extend() lấy ra từng phần tử của iterable rồi đưa vào list chứ không đưa thẳng cả iterable vào list 

patient_diagnoses = ["Sốt Xuất Huyết"]
def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()
    current_list.append(raw_diagnosis)
    return current_list

new_diagnosis = "  viEm phE QUan  "

updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)