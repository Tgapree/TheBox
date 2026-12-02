from datetime import datetime
from deepface import DeepFace  
import os
import shutil
import sqlite3
from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

FACE_DB = r"C:\Users\Pirac\OneDrive\Desktop\ManageData\FaceDB"
BASE_VAULT_DIR = r"./vault"

image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff')
video_extensions = ('.mp4', '.avi', '.mov', '.mkv')
doc_extensions = ('.pdf', '.docx', '.doc', '.xlsx', '.xls', '.txt', '.pptx', '.csv')

DISTANCE_THRESHOLD = 0.23
MODEL_NAME = 'Facenet'
DISTANCE_METRIC = 'cosine'

def classify_and_move(temp_file_path,original_filename,username):
    """
    temp_file_path: ตำแหน่งไฟล์ชั่วคราวที่อัปโหลดมาถึง Server (เช่น './temp_uploads/xyz.jpg')
    original_filename: ชื่อไฟล์ดั้งเดิม (เช่น 'my_dog.jpg')
    username: ชื่อบัญชีผู้ใช้ที่ส่งไฟล์มา (เช่น 'Pirachat')
    """
    user_vault = os.path.join(BASE_VAULT_DIR,username)
    os.makedirs(user_vault,exist_ok=True)

    file_lower = original_filename.lower()
    db_base_name = os.path.basename(FACE_DB).lower() 


    coon = sqlite3.connect('face_db.db')
    cursor = coon.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS face_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_name TEXT,
            detected_person TEXT,
            distance REAL,
            scan_time TEXT,
            username TEXT
        )
    ''')

    coon.commit()

    def save_move(source, target_folder, filename):
        os.makedirs(target_folder,exist_ok=True)
        final_path = os.path.join(target_folder,filename)

        counter = 1
        name_path,ext_path = os.path.splitext(filename)
        while os.path.exists(final_path):
            final_path = os.path.join(target_folder,f"{name_path} ({counter}){ext_path}")
            counter += 1

        shutil.move(source,final_path)

        return os.path.basename(final_path)
    

    if file_lower.endswith(video_extensions):
        target_dir = os.path.join(user_vault,"video_files")
        save_move(temp_file_path,target_dir,original_filename)
        coon.close()
        return "Video"
    
    if file_lower.endswith(doc_extensions):
        target_dir = os.path.join(user_vault,"doc_files")
        save_move(temp_file_path,target_dir,original_filename)
        coon.close()
        return "Document"
    
    if file_lower.endswith(image_extensions):
        try:
            with Image.open(temp_file_path) as img :
                extrated_text = pytesseract.image_to_string(img,lang = 'tha+eng')
                if len(extrated_text) > 8 :
                    target_dir = os.path.join(user_vault,"doc_files")
                    save_move(temp_file_path,target_dir,original_filename)
                    coon.close()

                    return "Imge (Document by OCR)"
                
        except Exception as ocr_error :
            print(f"\n OCR Warning] ไฟล์ {original_filename} สแกนข้อความไม่สำเร็จ: {ocr_error}")

        match_person = []
        unique_name = set()
        is_face_detected = False

        try:
            result = DeepFace.find(img_path = temp_file_path,db_path=FACE_DB,model_name=MODEL_NAME,distance_metric=DISTANCE_METRIC,enforce_detection=False,detector_backend='retinaface',silent=True)

            for face_result in result :
                if face_result is not None and not  face_result.empty and len(face_result) > 0  :
                    identity = face_result.iloc[0]["identity"]
                    deistance = face_result.iloc[0]["distance"]

                    if deistance <= DISTANCE_THRESHOLD :
                        is_face_detected = True
                        folder_name = os.path.basename(os.path.dirname(identity))
                        person = folder_name if folder_name.lower() != db_base_name else os.path.splitext(os.path.basename(identity))[0]
                        match_person.append((person,deistance))
                        unique_name.add(person)

                    elif DISTANCE_THRESHOLD < deistance <= 0.5 :
                        is_face_detected = True
                        match_person.append(("Unknown",deistance))
                        unique_name.add("Unknown")

        except Exception as face_error:
            print(f"\n[Face Error] ไฟล์ {original_filename} สแกนใบหน้าขัดข้อง: {face_error}")

        if not is_face_detected :
            target_dir = os.path.join(user_vault,"location_files")
            save_move(temp_file_path,target_dir,original_filename)
            coon.close()
            return "Image(Location)"
        

        else :
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            for person_name,dist in match_person :
                cursor.execute('''
                    INSERT INTO face_logs (file_name, detected_person, distance, scan_time, username)
                    VALUES (?, ?, ?, ?, ?)
                ''',(original_filename,person_name,float(dist),current_time,username))
            coon.commit()

            name_list = list(unique_name)

            for i , person_name in enumerate(name_list) :
                target_dir = os.path.join(user_vault,"Person",person_name)

                if i < len(name_list) - 1 :
                    os.makedirs(target_dir,exist_ok=True)
                    shutil.copy2(temp_file_path,os.path.join(target_dir,original_filename))

                else :
                    save_move(temp_file_path,target_dir,original_filename)

            coon.close()
            return f"Image (Face Detected: {','.join(name_list)})"
        
    target_dir = os.path.join(user_vault,"others")
    save_move(temp_file_path,target_dir,original_filename)
    coon.close()
    return "Others"





