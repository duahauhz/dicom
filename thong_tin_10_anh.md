# Thong tin 10 dicom theo CSV

Nguon du lieu: `train.csv/train.csv`

## Doi chieu ten

| ten moi | image_id goc |
|---|---|
| `dicom_1` | `000434271f63a053c4128a0ba6352c7f` |
| `dicom_2` | `00053190460d56c53cc3e57321387478` |
| `dicom_3` | `0005e8e3701dfb1dd93d53e2ff537b6e` |
| `dicom_4` | `0006e0a85696f6bb578e84fafa9a5607` |
| `dicom_5` | `0007d316f756b3fa0baea2ff514ce945` |
| `dicom_6` | `000ae00eb3942d27e0b97903dd563a6e` |
| `dicom_7` | `000d68e42b71d3eac10ccc077aba07c1` |
| `dicom_8` | `00150343289f317a0ad5629d5b7d9ef9` |
| `dicom_9` | `00176f7e1b1cb835123f95960b9a9efd` |
| `dicom_10` | `001d127bad87592efe45a5c7678f8b8d` |

## Tong hop

| ten moi | so dong trong CSV | nhan tim thay |
|---|---:|---|
| `dicom_1` | 3 | `No finding` |
| `dicom_2` | 3 | `No finding` |
| `dicom_3` | 5 | `Consolidation`, `Infiltration`, `Lung Opacity`, `Nodule/Mass` |
| `dicom_4` | 3 | `No finding` |
| `dicom_5` | 11 | `Aortic enlargement`, `Cardiomegaly`, `ILD`, `Pleural thickening`, `Pulmonary fibrosis` |
| `dicom_6` | 3 | `No finding` |
| `dicom_7` | 16 | `Aortic enlargement`, `Lung Opacity`, `Other lesion`, `Pleural thickening`, `Pulmonary fibrosis` |
| `dicom_8` | 17 | `Aortic enlargement`, `Cardiomegaly`, `Lung Opacity`, `Other lesion`, `Pleural effusion`, `Pleural thickening`, `Pulmonary fibrosis` |
| `dicom_9` | 3 | `No finding` |
| `dicom_10` | 6 | `Calcification`, `Pulmonary fibrosis` |

## Chi tiet

### `dicom_1`

- `No finding`, `class_id=14`, `rad_id=R6`
- `No finding`, `class_id=14`, `rad_id=R2`
- `No finding`, `class_id=14`, `rad_id=R3`

### `dicom_2`

- `No finding`, `class_id=14`, `rad_id=R11`
- `No finding`, `class_id=14`, `rad_id=R2`
- `No finding`, `class_id=14`, `rad_id=R7`

### `dicom_3`

- `Lung Opacity`, `class_id=7`, `rad_id=R10`, box=`(900.0,587.0)-(1205.0,888.0)`
- `Nodule/Mass`, `class_id=8`, `rad_id=R8`, box=`(932.0,567.0)-(1197.0,896.0)`
- `Infiltration`, `class_id=6`, `rad_id=R10`, box=`(900.0,587.0)-(1205.0,888.0)`
- `Lung Opacity`, `class_id=7`, `rad_id=R9`, box=`(905.0,583.0)-(1203.0,890.0)`
- `Consolidation`, `class_id=4`, `rad_id=R8`, box=`(932.0,567.0)-(1197.0,896.0)`

### `dicom_4`

- `No finding`, `class_id=14`, `rad_id=R11`
- `No finding`, `class_id=14`, `rad_id=R12`
- `No finding`, `class_id=14`, `rad_id=R16`

### `dicom_5`

- `Pulmonary fibrosis`, `class_id=13`, `rad_id=R9`, box=`(1392.0,702.0)-(1518.0,790.0)`
- `Pleural thickening`, `class_id=11`, `rad_id=R10`, box=`(818.0,677.0)-(987.0,939.0)`
- `Cardiomegaly`, `class_id=3`, `rad_id=R10`, box=`(902.0,1827.0)-(1829.0,2037.0)`
- `Pleural thickening`, `class_id=11`, `rad_id=R8`, box=`(621.0,673.0)-(1025.0,851.0)`
- `Pulmonary fibrosis`, `class_id=13`, `rad_id=R9`, box=`(804.0,716.0)-(857.0,920.0)`
- `Aortic enlargement`, `class_id=0`, `rad_id=R10`, box=`(1275.0,1039.0)-(1498.0,1241.0)`
- `ILD`, `class_id=5`, `rad_id=R9`, box=`(1847.0,1409.0)-(2093.0,2096.0)`
- `ILD`, `class_id=5`, `rad_id=R9`, box=`(535.0,1748.0)-(932.0,2013.0)`
- `Aortic enlargement`, `class_id=0`, `rad_id=R9`, box=`(1235.0,1021.0)-(1482.0,1281.0)`
- `Pleural thickening`, `class_id=11`, `rad_id=R9`, box=`(790.0,634.0)-(1047.0,725.0)`
- `Pulmonary fibrosis`, `class_id=13`, `rad_id=R10`, box=`(818.0,677.0)-(987.0,939.0)`

### `dicom_6`

- `No finding`, `class_id=14`, `rad_id=R2`
- `No finding`, `class_id=14`, `rad_id=R9`
- `No finding`, `class_id=14`, `rad_id=R1`

### `dicom_7`

- `Other lesion`, `class_id=9`, `rad_id=R8`, box=`(43.0,0.0)-(882.0,1435.0)`
- `Other lesion`, `class_id=9`, `rad_id=R10`, box=`(2108.0,1172.0)-(2284.0,1834.0)`
- `Other lesion`, `class_id=9`, `rad_id=R9`, box=`(2076.0,1171.0)-(2252.0,1800.0)`
- `Other lesion`, `class_id=9`, `rad_id=R9`, box=`(345.0,18.0)-(728.0,316.0)`
- `Pleural thickening`, `class_id=11`, `rad_id=R9`, box=`(469.0,303.0)-(781.0,369.0)`
- `Pulmonary fibrosis`, `class_id=13`, `rad_id=R9`, box=`(1355.0,616.0)-(1700.0,1177.0)`
- `Pleural thickening`, `class_id=11`, `rad_id=R9`, box=`(1184.0,246.0)-(1586.0,327.0)`
- `Aortic enlargement`, `class_id=0`, `rad_id=R9`, box=`(1068.0,517.0)-(1350.0,768.0)`
- `Other lesion`, `class_id=9`, `rad_id=R8`, box=`(2093.0,1200.0)-(2123.0,1244.0)`
- `Other lesion`, `class_id=9`, `rad_id=R8`, box=`(1182.0,1.0)-(2100.0,1484.0)`
- `Lung Opacity`, `class_id=7`, `rad_id=R10`, box=`(170.0,478.0)-(2034.0,1482.0)`
- `Other lesion`, `class_id=9`, `rad_id=R9`, box=`(10.0,1449.0)-(68.0,1687.0)`
- `Other lesion`, `class_id=9`, `rad_id=R9`, box=`(1285.0,0.0)-(1730.0,244.0)`
- `Other lesion`, `class_id=9`, `rad_id=R10`, box=`(329.0,0.0)-(1777.0,291.0)`
- `Lung Opacity`, `class_id=7`, `rad_id=R9`, box=`(1184.0,246.0)-(1586.0,327.0)`
- `Other lesion`, `class_id=9`, `rad_id=R8`, box=`(72.0,2076.0)-(162.0,2431.0)`

### `dicom_8`

- `Pleural thickening`, `class_id=11`, `rad_id=R8`, box=`(254.0,1261.0)-(402.0,1434.0)`
- `Aortic enlargement`, `class_id=0`, `rad_id=R10`, box=`(1240.0,464.0)-(1697.0,864.0)`
- `Pleural thickening`, `class_id=11`, `rad_id=R9`, box=`(209.0,1199.0)-(552.0,1396.0)`
- `Pulmonary fibrosis`, `class_id=13`, `rad_id=R9`, box=`(1932.0,1114.0)-(2203.0,1231.0)`
- `Pleural effusion`, `class_id=10`, `rad_id=R10`, box=`(1876.0,1103.0)-(2239.0,1334.0)`
- `Pleural effusion`, `class_id=10`, `rad_id=R9`, box=`(209.0,1199.0)-(552.0,1396.0)`
- `Pleural thickening`, `class_id=11`, `rad_id=R9`, box=`(1800.0,1019.0)-(2269.0,1291.0)`
- `Other lesion`, `class_id=9`, `rad_id=R8`, box=`(1129.0,302.0)-(1347.0,845.0)`
- `Aortic enlargement`, `class_id=0`, `rad_id=R9`, box=`(869.0,477.0)-(1666.0,879.0)`
- `Lung Opacity`, `class_id=7`, `rad_id=R10`, box=`(1876.0,1103.0)-(2239.0,1334.0)`
- `Pleural effusion`, `class_id=10`, `rad_id=R8`, box=`(254.0,1261.0)-(402.0,1434.0)`
- `Lung Opacity`, `class_id=7`, `rad_id=R9`, box=`(1932.0,1114.0)-(2203.0,1231.0)`
- `Pleural effusion`, `class_id=10`, `rad_id=R8`, box=`(2054.0,1112.0)-(2282.0,1329.0)`
- `Cardiomegaly`, `class_id=3`, `rad_id=R8`, box=`(818.0,1053.0)-(1913.0,1340.0)`
- `Pulmonary fibrosis`, `class_id=13`, `rad_id=R9`, box=`(629.0,1185.0)-(821.0,1265.0)`
- `Pleural thickening`, `class_id=11`, `rad_id=R8`, box=`(2054.0,1112.0)-(2282.0,1329.0)`
- `Aortic enlargement`, `class_id=0`, `rad_id=R8`, box=`(1347.0,468.0)-(1675.0,849.0)`

### `dicom_9`

- `No finding`, `class_id=14`, `rad_id=R5`
- `No finding`, `class_id=14`, `rad_id=R12`
- `No finding`, `class_id=14`, `rad_id=R7`

### `dicom_10`

- `Pulmonary fibrosis`, `class_id=13`, `rad_id=R9`, box=`(2042.0,631.0)-(2225.0,1018.0)`
- `Pulmonary fibrosis`, `class_id=13`, `rad_id=R10`, box=`(1069.0,373.0)-(1298.0,831.0)`
- `Calcification`, `class_id=2`, `rad_id=R10`, box=`(1069.0,373.0)-(1298.0,831.0)`
- `Pulmonary fibrosis`, `class_id=13`, `rad_id=R10`, box=`(2052.0,852.0)-(2112.0,884.0)`
- `Pulmonary fibrosis`, `class_id=13`, `rad_id=R9`, box=`(839.0,381.0)-(1295.0,1064.0)`
- `Pulmonary fibrosis`, `class_id=13`, `rad_id=R8`, box=`(884.0,379.0)-(1303.0,1094.0)`
