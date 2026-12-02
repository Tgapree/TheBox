from fastapi import FastAPI,UploadFile,File,Form,Header,HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import sqlite3
import os
import shutil

#----------------------------------------classifier--------------------------------------------#
from classifier import classify_and_move 

app = FastAPI(title="TheHox")


app.add_middleware(
    CORSMiddleware,allow_origins=["*"],allow_credentials = True,allow_methods = ["*"],allow_headers = ["*"]
)

DB_PATH = 'face_db.db'
TEMP_DIR = './temp_uploads'

os.makedirs(TEMP_DIR,exist_ok=True)

def init_user_db():
    coon = sqlite3.connect(DB_PATH)
    cursor = coon.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            api_key TEXT UNIQUE
        )
    ''')

    try : 
        cursor.execute("""
            INSERT INTO users (username, password, api_key) 
            VALUES (?, ?, ?)
        """, ("Pirachat", "0877048019Vv", "token_pirachat_999"))

        coon.commit()
    except sqlite3.IntegrityError:
        pass
    finally:
        coon.close()


init_user_db()

#ประตูที่ 1: ระบบล็อกอินเพื่อขอรับรหัสลับประจำเครื่อง (/api/login)
@app.post("/api/login")
def login(username:str = Form(...),password:str = Form(...)):
    coon = sqlite3.connect(DB_PATH)
    cursor = coon.cursor()
    cursor.execute("SELECT api_key FROM users WHERE username = ? AND password = ?",(username,password))
    user = cursor.fetchone()
    coon.close()

    if user:
        return {
            "status": "success", 
            "message": "ยินดีต้อนรับเข้าสู่ระบบ", 
            "api_key": user[0]
        }
    else:
        raise HTTPException(status_code=401, detail="ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง")




#ประตูที่ 2: ระบบรับไฟล์จากแอปแล้วส่งต่อให้ AI แยกหมวดหมู่ (/api/upload)
@app.post("/api/upload")
async def upload_file(
    myfile:UploadFile = File(...),authorization:str = Header(None)):
    #ตรวจสอบการเข้าถึง
    if not authorization :
        raise HTTPException(status_code=401, detail="ปฏิเสธการเข้าถึง: ไม่พบ Token ประจำเครื่อง")
    #ค้นหาToken เป็นของใคร
    coon = sqlite3.connect(DB_PATH)
    curson = coon.cursor()
    curson.execute("SELECT username FROM users WHERE api_key = ?",(authorization,))
    user = curson.fetchone()
    coon.close()

    if not user :
        raise HTTPException(status_code=401, detail="ปฏิเสธการเข้าถึง: Token ไม่ถูกต้องหรือหมดอายุ")
    
    username = user[0]
    print(f"\n[Incoming] คุณ {username} กำลังอัปโหลดไฟล์: {myfile.filename}")

    #สตีมข้อมูลขากเน็ตลงโฟเดอร์ชั่วคร้าว
    temp_file_path = os.path.join(TEMP_DIR,f"upload_{os.getpid()}_{myfile.filename}")
    try:
        with open(temp_file_path,"wb") as buffer:
            shutil.copyfileobj(myfile.file,buffer)

        result_category = classify_and_move(temp_file_path,myfile.filename,username)
        print(f"[Success] คัดแยกเสร็จสิ้น ➔ ประเภท: {result_category}")
        return {
            "status": "success", 
            "message": "อัปโหลดและประมวลผลไฟล์เรียบร้อยแล้ว",
            "account": username,
            "category_result": result_category
        }
    except Exception as server_error :
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)

        print(f"[Error] เกิดข้อผิดพลาดในระบบคัดแยก: {server_error}")
        raise HTTPException(status_code=500, detail=f"Server ขัดข้องภายใน: {str(server_error)}")
    
if __name__ == "__main__":
    uvicorn.run(app,host="0.0.0.0",port=8000)



    

    

