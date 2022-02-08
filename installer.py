
import os
import shutil
import sys 

carpeta = os.environ["ProgramFiles"] + "\\SCSV_Navidad"

contenido = os.listdir((sys._MEIPASS + "\\Resources"))

ejecutable = (sys._MEIPASS + "\\exe")


system32 = os.path.join(os.environ['SystemRoot'], 'SysNative' if sys.platform == '32bit' else 'System32')





if __name__ == "__main__":
    print("Santa Clause se va a hacer cargo de la instalacion del fondo de pantalla espera un momento")

    try:
        os.mkdir(carpeta)

    except:
        print("Nuestros duendes encontraron un problema porfavor contacta con soporte")

    for elem in contenido:
        
        try:
            
            shutil.move(((sys._MEIPASS + "\\Resources")+"\\"+elem),carpeta)
        except Exception:
            print("Archivo %s ya existe en el destino error: " %(elem),Exception)

    try:
        shutil.move(ejecutable+"\\Navidad_SCSV.scr",system32)
    except PermissionError: 
        print("Nesecitas permisos de administrador")
        
    print("Instalacion finalizada disfrute de su fondo de pantalla y felices fiestas")
    input()

    