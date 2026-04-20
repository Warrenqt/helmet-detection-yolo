import os
import xml.etree.ElementTree as ET

xml_dir = r"C:\Users\CCSLAB4_PC8\Desktop\warren task3\dataset\annotations"
output_dir = r"C:\Users\CCSLAB4_PC8\Desktop\warren task3\dataset\labels"

os.makedirs(output_dir, exist_ok=True)

# EXACT class name from your XML
classes = ["With Helmet"]

def convert(size, box):
    dw = 1.0 / size[0]
    dh = 1.0 / size[1]

    x_center = (box[0] + box[1]) / 2.0
    y_center = (box[2] + box[3]) / 2.0
    width = box[1] - box[0]
    height = box[3] - box[2]

    return (
        x_center * dw,
        y_center * dh,
        width * dw,
        height * dh
    )

for xml_file in os.listdir(xml_dir):
    tree = ET.parse(os.path.join(xml_dir, xml_file))
    root = tree.getroot()

    size = root.find("size")
    w = int(size.find("width").text)
    h = int(size.find("height").text)

    filename = root.find("filename").text
    txt_filename = filename.replace(".png", ".txt").replace(".jpg", ".txt")

    with open(os.path.join(output_dir, txt_filename), "w") as f:
        for obj in root.findall("object"):
            cls = obj.find("name").text

            if cls not in classes:
                continue

            cls_id = classes.index(cls)

            xmlbox = obj.find("bndbox")
            xmin = float(xmlbox.find("xmin").text)
            xmax = float(xmlbox.find("xmax").text)
            ymin = float(xmlbox.find("ymin").text)
            ymax = float(xmlbox.find("ymax").text)

            bb = convert((w, h), (xmin, xmax, ymin, ymax))

            f.write(f"{cls_id} {' '.join(map(str, bb))}\n")

print("✅ Conversion done!")