# dicom

Bo du lieu DICOM va ket qua gan nhan bbox tu `train.csv`.

## Noi dung chinh

- `dicom_1.dicom` den `dicom_10.dicom`: 10 anh DICOM da duoc doi ten theo thu tu.
- `train.csv/train.csv`: file annotation goc.
- `dicom_name_map.csv`: bang doi chieu giua ten `dicom_N` va `image_id` goc trong CSV.
- `thong_tin_10_anh.md`: tong hop thong tin 10 anh va cac bbox.
- `render_bboxes_to_png.py`: script doc DICOM, ve bbox va xuat PNG.
- `png_bbox_10_anh/`: cac anh PNG da ve bbox cho 10 anh.

## Cach render lai PNG

```powershell
python .\render_bboxes_to_png.py --ids dicom_1 dicom_2 dicom_3 dicom_4 dicom_5 dicom_6 dicom_7 dicom_8 dicom_9 dicom_10 --output-dir .\png_bbox_10_anh
```
