from tabulate import tabulate
class Patient:
    def __init__(self, id, name, age,disease_name, examination_fee, medicine_fee , test_fee , insurance_discount, total_hospital_fee, fee_type ):
        self.id = id
        self.name = name
        self.age = age
        self.disease_name = disease_name
        self.examination_fee = examination_fee
        self.medicine_fee = medicine_fee
        self.test_fee = test_fee
        self.insurance_discount = insurance_discount
        self.total_hospital_fee = 0
        self.fee_type = ""
        
        self.calculate_hospital_fee()
        self.classify_fee()

    def calculate_hospital_fee(self):
        total =  self.examination_fee + self.medicine_fee + self.test_fee - self.insurance_discount
        if total >= 0:
            self.total_hospital_fee = total
        else:
            self.total_hospital_fee = 0
            
    def classify_fee(self):
        if self.total_hospital_fee < 500000:
            self.fee_type = "Thấp"
        elif self.total_hospital_fee >= 500000 and self.total_hospital_fee < 2000000:
            self.fee_type = "Trung bình"
        elif self.total_hospital_fee >= 2000000 and self.total_hospital_fee < 5000000:
            self.fee_type = "Cao"
        else:
            self.fee_type = "Rất cao"
        
class PatientManager:
    def __init__(self):
        self.patients = []
        
    def id_duplicate(self, id):
        for i, patient in enumerate(self.patients):
            if patient.id == id:
                return i
            return -1

    def add_patient(self):
        while True:
            patient_id = input("Nhập mã bệnh nhân : ").strip().upper()
            if not patient_id :
                print("Mã bệnh nhân không được rộng!")
                continue
            if self.id_duplicate(patient_id) == -1:
                print("Mã bệnh nhân không được trùng!")
                continue
            break

        while True:
            name_patient = input("Nhập họ tên bệnh nhân : ").strip()
            if not name_patient :
                print("Họ Tên bệnh nhân không được rỗng! ")
                continue
            break
        
        while True:
            disease_name = input("Nhập tên bệnh hoặc lý do khám : ").strip()
            if not disease_name:
                print("Tên bệnh hoặc lý do khám không được rỗng!")
                continue
            break
    
        while True:
            try:
                patient_age = int(input("Nhập tuổi bệnh nhân : "))
                if patient_age < 0 or patient_age > 120:
                    print("Tuổi phải là số từ 0 đến 120!")
                    continue
                break
            except ValueError:
                print("Tuổi không hợp lệ!")
                continue
        
        while True:
            try:
                examination_fee = int(input("Nhập phí khám : "))
                medicine_fee = int(input("Nhập phí thuốc: "))
                test_fee = int(input("Nhập phí xét nghiệm: "))
                insurance_discount = int(input("Nhập bảo hiểm hỗ trợ: "))
                if examination_fee < 0 or medicine_fee < 0 or test_fee < 0 or insurance_discount < 0:
                    print("Dữ liệu phải lớn hơn hoặc bằng 0 , vui lòng nhập lại!")
                    continue
                break
            except ValueError :
                print("Dữ liệu không hợp lệ!")
                continue
                    
        self.patients.append([patient_id, name_patient, disease_name, patient_age, examination_fee, medicine_fee, test_fee, insurance_discount]) 
        print("Thêm thành công")
        
    def show_all(self):
        if not self.patients:
            print("Danh sách bệnh nhân đang rỗng!")
            return
        headers = ["Mã bệnh nhân", "Họ tên bệnh nhân", "tuổi", "Tên bệnh hoặc lý do khám", "Phí khám", "Phí thuốc", "Phí xét nghiệm", "Bảo hiểm hỗ trợ", "Tổng viện phí", "Phân loại viện phí"]
        patient = []
        for pa in self.patients:
            patient.append(pa.id, pa.name, pa.age, pa.disease_name, pa.examination_fee, pa.test_fee , pa.insurance_discount, pa.total_hospital_fee , pa.fee_type)
        print(tabulate, headers = headers, tablefmt = "grid")
    
    def delete_patient(self):
        id = input("Nhập mã bệnh nhân muốn xóa: ")
        index = self.id_duplicate(id)
        if index == -1:
            print("Không tìm thấy bệnh nhân muốn xóa")
            return
        confirm = input("Bạn có chắc muốn xóa bệnh nhân không (Y/N)").upper()
        if confirm == "Y":
            self.patients.pop(index)
            print("Xóa thành công")
        elif confirm == "N":
            print("Đang hủy thao tác")
            return
        else:
            print("Lựa chọn không hợp lệ!")
            return
    def search_patient(self):
        keyword = input("Nhập tên bệnh nhân hoặc tên bệnh bạn muốn tìm : ")
        table = []
        if keyword in self.name or keyword in self.disease_name:
            table.append(self.id, self.name, self.age, self.disease_name, self.examination_fee, self.medicine_fee , self.test_fee , self.insurance_discount, self.total_hospital_fee, self.fee_type )
        
        print("Không tìm thấy chủ hộ phù hợp")
        
def main():
    manager = PatientManager()
    while True:
        choice = int(input("""================ MENU ================
        1. Hiển thị danh sách bệnh nhân
        2. Thêm bệnh nhân mới
        3. Cập nhật viện phí bệnh nhân
        4. Xóa bệnh nhân
        5. Tìm kiếm bệnh nhân
        6. Thoát
        =====================================
        Nhập lựa chọn của bạn: """))
        
        match choice:
            case 1:
                manager.show_all
            case 2:
                manager.add_patient()
            case 4:
                manager.delete_patient
            case 5:
                manager.search_patient
            case 6:
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý bệnh nhân!")
                break
                
                
main()