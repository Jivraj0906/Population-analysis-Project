Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

================================================================== RESTART: C:\Users\Dell\OneDrive\ドキュメント\project p.py =================================================================
Traceback (most recent call last):
  File "C:\Users\Dell\OneDrive\ドキュメント\project p.py", line 16, in <module>
    data = pd.read_excel(r"C:\Users\Dell\Downloads\Untitled.xlsx")
  File "C:\Users\Dell\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\pandas\io\excel\_base.py", line 481, in read_excel
    io = ExcelFile(
  File "C:\Users\Dell\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\pandas\io\excel\_base.py", line 1604, in __init__
    ext = inspect_excel_format(
  File "C:\Users\Dell\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\pandas\io\excel\_base.py", line 1452, in inspect_excel_format
    with get_handle(
  File "C:\Users\Dell\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\pandas\io\common.py", line 935, in get_handle
    handle = open(handle, ioargs.mode)
FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Users\\Dell\\Downloads\\Untitled.xlsx'

================================================================== RESTART: C:\Users\Dell\OneDrive\ドキュメント\project p.py =================================================================
        srcStateName  StateCode  ... YearCode                              Year
0              Bihar         10  ...     2011  Financial Year (Apr - Mar), 2011
1              Bihar         10  ...     2011  Financial Year (Apr - Mar), 2011
2        West Bengal         19  ...     2011  Financial Year (Apr - Mar), 2011
3             Odisha         21  ...     2011  Financial Year (Apr - Mar), 2011
4     Andhra Pradesh         28  ...     2011  Financial Year (Apr - Mar), 2011
...              ...        ...  ...      ...                               ...
5904     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5905     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5906     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5907     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5908      Puducherry         34  ...     2011  Financial Year (Apr - Mar), 2011

[5909 rows x 21 columns]
srcStateName               0
StateCode                  0
srcDistrictName            0
DistrictCode               0
srcSubDistrictName         0
Tehsilcode                 0
srcYear                    0
TotalHouseholds            0
TotalPopulation            0
MaleHouseholds             0
FemaleHouseholds           0
TransgenderHouseholds      0
NeverMarriedPersons        0
CurrentlyMarriedPersons    0
WidowedPersons             0
SeparatedPersons           0
DivorcedPersons            0
MaleHeadedHouseholds       0
WomenHeadedHouseholds      0
YearCode                   0
Year                       0
dtype: int64
There is no null values in dataset
Describing the dataset
       TotalPopulation
count     5.909000e+03
mean      1.500579e+05
std       1.427756e+05
min       1.690000e+02
25%       5.355900e+04
50%       1.120130e+05
75%       1.984190e+05
max       1.781081e+06
Info of the dataset
<class 'pandas.DataFrame'>
RangeIndex: 5909 entries, 0 to 5908
Data columns (total 21 columns):
 #   Column                   Non-Null Count  Dtype
---  ------                   --------------  -----
 0   srcStateName             5909 non-null   str  
 1   StateCode                5909 non-null   int64
 2   srcDistrictName          5909 non-null   str  
 3   DistrictCode             5909 non-null   int64
 4   srcSubDistrictName       5909 non-null   str  
 5   Tehsilcode               5909 non-null   int64
 6   srcYear                  5909 non-null   int64
 7   TotalHouseholds          5909 non-null   int64
 8   TotalPopulation          5909 non-null   int64
 9   MaleHouseholds           5909 non-null   int64
 10  FemaleHouseholds         5909 non-null   int64
 11  TransgenderHouseholds    5909 non-null   int64
 12  NeverMarriedPersons      5909 non-null   int64
 13  CurrentlyMarriedPersons  5909 non-null   int64
 14  WidowedPersons           5909 non-null   int64
 15  SeparatedPersons         5909 non-null   int64
 16  DivorcedPersons          5909 non-null   int64
 17  MaleHeadedHouseholds     5909 non-null   int64
 18  WomenHeadedHouseholds    5909 non-null   int64
 19  YearCode                 5909 non-null   int64
 20  Year                     5909 non-null   str  
dtypes: int64(17), str(4)
memory usage: 969.6 KB
None
<bound method NDFrame.head of         srcStateName  StateCode  ... YearCode                              Year
0              Bihar         10  ...     2011  Financial Year (Apr - Mar), 2011
1              Bihar         10  ...     2011  Financial Year (Apr - Mar), 2011
2        West Bengal         19  ...     2011  Financial Year (Apr - Mar), 2011
3             Odisha         21  ...     2011  Financial Year (Apr - Mar), 2011
4     Andhra Pradesh         28  ...     2011  Financial Year (Apr - Mar), 2011
...              ...        ...  ...      ...                               ...
5904     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5905     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5906     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5907     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5908      Puducherry         34  ...     2011  Financial Year (Apr - Mar), 2011

[5909 rows x 21 columns]>
<bound method NDFrame.tail of         srcStateName  StateCode  ... YearCode                              Year
0              Bihar         10  ...     2011  Financial Year (Apr - Mar), 2011
1              Bihar         10  ...     2011  Financial Year (Apr - Mar), 2011
2        West Bengal         19  ...     2011  Financial Year (Apr - Mar), 2011
3             Odisha         21  ...     2011  Financial Year (Apr - Mar), 2011
4     Andhra Pradesh         28  ...     2011  Financial Year (Apr - Mar), 2011
...              ...        ...  ...      ...                               ...
5904     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5905     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5906     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5907     Lakshadweep         31  ...     2011  Financial Year (Apr - Mar), 2011
5908      Puducherry         34  ...     2011  Financial Year (Apr - Mar), 2011

[5909 rows x 21 columns]>
srcStateName
Lakshadweep                      64010
Chandigarh                       66077
Daman And Diu                   127453
Dadra & Nagar Haveli            214842
Andaman & Nicobar Islands       276860
Sikkim                          412574
Puducherry                      475551
Mizoram                         528466
Goa                             944365
Arunachal Pradesh              1021824
Nagaland                       1459531
Manipur                        2361129
Meghalaya                      2564624
Tripura                        2994168
Nct Of Delhi                   5103871
Himachal Pradesh               5940056
Uttarakhand                    7231745
Jammu & Kashmir                8822753
Haryana                       16035621
Punjab                        16864339
Chhattisgarh                  19583938
Telangana                     23397276
Kerala                        27232419
Jharkhand                     27397111
Assam                         28451916
Gujarat                       34538246
Andhra Pradesh                36065455
Odisha                        36516127
Karnataka                     38183242
Tamilnadu                     39644183
Madhya Pradesh                51674829
Rajasthan                     54412419
Maharashtra                   63985959
West Bengal                   70768255
Bihar                         98552478
Uttar Pradesh                162778694
Name: TotalPopulation, dtype: int64
            MaleHouseholds  FemaleHouseholds
Tehsilcode                                  
0                    22713             21419
1                 65187333          59895199
2                 62507627          57677265
3                 60625295          55909154
4                 50836982          47194476
...                    ...               ...
62                   86404             81749
63                  104063            101064
64                   62582             59458
65                   22659             22476
66                    9868              9264

[67 rows x 2 columns]
After Normalisation

      TotalHouseholds  TotalPopulation  FemaleHouseholds  TransgenderHouseholds
0            0.360799         0.252144          0.256615               0.031567
1            0.055832         0.054867          0.056260               0.010147
2            0.172187         0.117544          0.122744               0.016911
3            0.054172         0.035701          0.037416               0.010147
4            0.034672         0.020967          0.021636               0.001127
...               ...              ...               ...                    ...
5904         0.004917         0.004066          0.004225               0.000000
5905         0.007200         0.006494          0.006944               0.000000
5906         0.003273         0.002403          0.002569               0.001127
5907         0.004961         0.005599          0.005820               0.002255
5908         0.073049         0.043595          0.046528               0.001127

[5909 rows x 4 columns]
      NeverMarriedPersons  CurrentlyMarriedPersons  WidowedPersons
0                0.277429                 0.223754        0.186743
1                0.058096                 0.054375        0.053324
2                0.119850                 0.120594        0.132513
3                0.034220                 0.037819        0.044066
4                0.017992                 0.023978        0.040875
...                   ...                      ...             ...
5904             0.004027                 0.004438        0.003743
5905             0.006797                 0.006418        0.008726
5906             0.002125                 0.002782        0.004097
5907             0.004994                 0.006594        0.005988
5908             0.036371                 0.049091        0.092977

[5909 rows x 3 columns]
      SeparatedPersons  ...  WomenHeadedHouseholds
0             0.211390  ...               0.114644
1             0.005969  ...               0.024756
2             0.027439  ...               0.068611
3             0.019813  ...               0.020816
4             0.018901  ...               0.018272
...                ...  ...                    ...
5904          0.000829  ...               0.004062
5905          0.000912  ...               0.017138
5906          0.000829  ...               0.008232
5907          0.000166  ...               0.013382
5908          0.116223  ...               0.053237

[5909 rows x 4 columns]
Predicted Total Housholds for Total Population 250M : [[3.06349993e+08]]

Mean Squared Error (MSE): 0.0006
R-Square Score: 0.9395
