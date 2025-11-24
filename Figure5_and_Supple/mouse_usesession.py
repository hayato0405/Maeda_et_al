"""
session for analysis
same as Wang_et_al_2024/IntermediateFunctions/Session_repeat(alternate)/repeat_XX_20240427.m
in https://github.com/funamizu-lab/Wang_et_al_2024
"""

def return_analysis_dir_repeat(target_region): 
    print("repeat")

    if target_region == "AC":
        depth_def = 1
        analysis_dir = [
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/AC/2021-10-06_10-23-36_done_W03_AC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/AC/2021-10-07_09-54-42_done_W03_AC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/AC/2021-10-08_10-01-28_done_W03_AC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/AC/2021-10-27_10-16-37_W03_AC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/AC/2021-10-28_10-30-25_W03_AC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/AC/2021-10-29_09-58-38_W03_AC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/AC/2021-12-01_10-00-35_W06_AC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/AC/2021-12-22_10-50-29_W06_AC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/AC/2021-12-23_10-26-23_W06_AC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/AC/2021-12-24_09-41-09_W06_AC_R_3rd',

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W22/AC/2022-03-23_11-27-12_W22_AC_L_1st_ONE_SIDE_BAD_LICK_SIGNALS',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W22/AC/2022-03-24_12-10-59_W22_AC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W22/AC/2022-03-25_12-11-45_W22_AC_L_3rd_UNKNOWN_CHUNK_SPOUT_ERROR',

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/AC/2022-11-22_17-09-43_W31_AC_L_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/AC/2022-11-24_17-16-45_W31_AC_L_2nd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/AC/2022-12-16_14-14-57_W31_AC_R_3rd_AfterLED'
            ]
    
    elif target_region == "OFC":
        depth_def = 1
        analysis_dir = [
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/a17/OFC/2021-08-20_11-48-50_a17_OFC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/a17/OFC/2021-08-22_13-21-57_a17_OFC_L_3rd',
        
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/OFC/2021-09-29_10-07-13_done_W03_OFC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/OFC/2021-09-30_09-59-21_done_W03_OFC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/OFC/2021-10-01_10-20-44_done_W03_OFC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/OFC/2021-10-20_15-32-06_W03_OFC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/OFC/2021-10-21_09-51-31_W03_OFC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/OFC/2021-10-22_09-51-54_W03_OFC_R_3rd',

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/OFC/2021-11-25_10-22-56_W06_OFC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/OFC/2021-11-26_10-35-15_W06_OFC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/OFC/2021-12-15_10-18-47_W06_OFC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/OFC/2021-12-17_10-10-57_W06_OFC_R_2nd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W22/OFC/2022-03-30_11-08-24_W22_OFC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W22/OFC/2022-03-31_11-03-48_W22_OFC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/OFC/2022-12-01_15-12-46_W31_OFC_L_2nd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/OFC/2022-12-02_16-46-39_W31_OFC_L_3rd_AfterLED_Special_Program',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/OFC/2022-12-23_11-15-58_W31_OFC_R_3rd_after_LED'  
            ]
    
    elif target_region == "PPC":
        depth_def = 1
        analysis_dir = [
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/PPC/2021-09-23_11-31-16_unknown_errors_W03_PPC_L_2nd_ReAnalyze',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/PPC/2021-09-24_11-31-29_done_W03_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/PPC/2021-10-13_10-02-32_done_W03_PPC_R_1st_LICK_IS_NOT_GOOD',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/PPC/2021-10-14_09-58-17_done_W03_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/PPC/2021-10-15_10-01-00_unknown_errors_W03_PPC_R_3rd_ReAnalyze',

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/PPC/2021-11-17_09-38-29_W06_PPC_L_1st_errorMakingSpikeFiles',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/PPC/2021-11-18_09-26-10_W06_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/PPC/2021-11-19_09-35-31_W06_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/PPC/2021-12-09_10-20-55_W06_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/PPC/2021-12-10_10-10-18_W06_PPC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W22/PPC/2022-03-16_10-50-06_W22_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W22/PPC/2022-03-17_13-17-12_W22_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W22/PPC/2022-03-18_09-22-08_W22_PPC_L_3rd',

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/PPC/2022-11-16_14-10-42_W31_PPC_L_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/PPC/2022-11-17_15-02-34_W31_PPC_L_2nd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/PPC/2022-11-18_14-05-01_W31_PPC_L_3rd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/PPC/2022-12-07_16-03-52_W31_PPC_R_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/PPC/2022-12-08_15-41-46_W31_PPC_R_2nd_AfterLED'
            ]
        
    elif target_region == "HPC":
        depth_def = 2
        analysis_dir = [
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/PPC/2021-09-23_11-31-16_unknown_errors_W03_PPC_L_2nd_ReAnalyze',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/PPC/2021-09-24_11-31-29_done_W03_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/PPC/2021-10-13_10-02-32_done_W03_PPC_R_1st_LICK_IS_NOT_GOOD',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/PPC/2021-10-14_09-58-17_done_W03_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W03/PPC/2021-10-15_10-01-00_unknown_errors_W03_PPC_R_3rd_ReAnalyze',

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/PPC/2021-11-17_09-38-29_W06_PPC_L_1st_errorMakingSpikeFiles',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/PPC/2021-11-18_09-26-10_W06_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/PPC/2021-11-19_09-35-31_W06_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/PPC/2021-12-09_10-20-55_W06_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W06/PPC/2021-12-10_10-10-18_W06_PPC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W22/PPC/2022-03-16_10-50-06_W22_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W22/PPC/2022-03-17_13-17-12_W22_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W22/PPC/2022-03-18_09-22-08_W22_PPC_L_3rd',

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/PPC/2022-11-16_14-10-42_W31_PPC_L_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/PPC/2022-11-17_15-02-34_W31_PPC_L_2nd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/PPC/2022-11-18_14-05-01_W31_PPC_L_3rd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/PPC/2022-12-07_16-03-52_W31_PPC_R_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/repeat/W31/PPC/2022-12-08_15-41-46_W31_PPC_R_2nd_AfterLED'
        ]


    return analysis_dir, depth_def

def return_analysis_dir_alternate(target_region):
    print("alternate")

    if target_region == "AC":
        depth_def = 1
        analysis_dir = [
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/AC/2021-10-07_12-18-02_done_W02_AC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/AC/2021-10-08_12-43-01_done_W02_AC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/AC/2021-10-27_12-26-46_W02_AC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/AC/2021-10-29_12-05-00_W02_AC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/AC/2021-12-23_12-56-11_W13_AC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/AC/2022-02-02_11-18-01_W13_AC_R_1st_STRANGE_ERROR',    
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/AC/2022-02-03_11-19-35_W13_AC_R_2nd',

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/AC/2022-03-09_11-57-54_W14_AC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/AC/2022-03-10_11-42-28_W14_AC_L_2nd',

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/AC/2022-08-03_10-52-56_W25_AC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/AC/2022-08-04_11-15-17_W25_AC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/AC/2022-08-05_11-45-05_W25_AC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/AC/2022-08-10_11-17-37_W25_AC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/AC/2022-08-12_10-41-32_W25_AC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/AC/2022-09-07_10-49-35_W27_AC_L_1st' , 
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/AC/2022-09-08_10-58-07_W27_AC_L_2nd'  ,
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/AC/2022-10-05_11-01-43_W27_AC_R_1st'  ,
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/AC/2022-10-06_11-48-25_W27_AC_R_2nd'  ,

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/AC/2022-09-14_14-56-04_W28_AC_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/AC/2022-09-15_14-47-34_W28_AC_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/AC/2022-09-16_15-06-18_W28_AC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/AC/2022-10-12_14-50-30_W28_AC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/AC/2022-10-13_14-58-52_W28_AC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/AC/2022-10-14_11-36-56_W28_AC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W29/AC/2022-12-07_13-03-56_W29_AC_L_1st_AfterLED',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/AC/2022-11-16_11-17-37_W30_AC_L_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/AC/2022-11-17_11-41-35_W30_AC_L_2nd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/AC/2022-11-18_11-02-07_W30_AC_L_3rd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/AC/2022-12-14_11-08-53_W30_AC_R_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/AC/2022-12-15_10-55-46_W30_AC_R_2nd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/AC/2022-12-16_11-30-32_W30_AC_R_3rd_AfterLED'
            ]
        
    elif target_region == "OFC":
        depth_def = 1
        analysis_dir = [
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/OFC/2021-10-13_12-22-17_done_W02_OFC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/OFC/2021-10-14_12-16-49_done_W02_OFC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/OFC/2021-10-15_12-23-24_done_W02_OFC_R_3rd',

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/OFC/2021-12-17_12-23-31_W13_OFC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/OFC/2022-01-26_13-16-06_W13_OFC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/OFC/2022-03-02_11-16-17_W14_OFC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/OFC/2022-03-03_11-37-27_W14_OFC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/OFC/2022-03-04_11-27-52_W14_OFC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/OFC/2022-03-16_13-50-15_W14_OFC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/OFC/2022-03-17_10-26-12_W14_OFC_R_2nd_klsrt_err',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/OFC/2022-03-18_12-10-33_W14_OFC_R_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/OFC/2022-10-06_18-47-58_W25_OFC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/OFC/2022-10-07_15-25-12_W25_OFC_R_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/OFC/2022-09-14_11-18-11_W27_OFC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/OFC/2022-09-15_11-09-51_W27_OFC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/OFC/2022-09-16_11-08-14_W27_OFC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/OFC/2022-10-19_11-13-05_W27_OFC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/OFC/2022-10-20_10-45-48_W27_OFC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/OFC/2022-10-21_11-21-51_W27_OFC_R_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/OFC/2022-09-28_14-02-36_W28_OFC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/OFC/2022-09-29_14-25-57_W28_OFC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/OFC/2022-09-30_14-09-11_W28_OFC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/OFC/2022-10-19_14-41-41_W28_OFC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/OFC/2022-10-20_13-42-18_W28_OFC_R_2nd_ONE_SIDE_LICK_BAD',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/OFC/2022-10-21_15-01-50_W28_OFC_R_3rd',
        
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/OFC/2022-12-01_11-00-47_W30_OFC_L_2nd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/OFC/2022-12-02_10-41-58_W30_OFC_L_3rd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/OFC/2022-12-21_11-11-03_W30_OFC_R_1st_after_LED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/OFC/2022-12-22_11-28-37_W30_OFC_R_2nd_after_LED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/OFC/2022-12-23_14-11-14_W30_OFC_R_3rd_after_LED_NOT_YET_ANALYZED'
        ]

    elif target_region == "HPC":
        depth_def = 2
        analysis_dir = [
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-09-29_12-26-13_done_W02_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-09-30_12-27-29_done_W02_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-10-01_12-28-17_done_W02_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-10-20_13-45-30_W02_PPC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-10-21_12-11-45_W02_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-10-22_12-02-56_W02_PPC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/PPC/2021-11-17_11-43-49_W13_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/PPC/2022-01-21_12-17-30_W13_PPC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/PPC/2022-02-23_10-23-14_W14_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/PPC/2022-02-24_11-01-29_W14_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/PPC/2022-02-25_11-08-16_W14_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/PPC/2022-04-13_12-01-02_W14_PPC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/PPC/2022-04-14_11-18-41_W14_PPC_R_2nd_Not_Yet_Analyzed',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W23/PPC/2022-06-08_10-37-29_W23_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W23/PPC/2022-06-10_10-31-40_W23_PPC_L_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-07-27_10-53-31_W25_PPC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-07-28_10-44-00_W25_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-07-29_10-46-52_W25_PPC_R_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-09-28_16-51-08_W25_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-09-29_17-07-39_W25_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-09-30_16-42-45_W25_PPC_L_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/PPC/2022-08-31_10-03-53_W27_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/PPC/2022-09-01_10-45-13_W27_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/PPC/2022-09-28_10-55-34_W27_PPC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/PPC/2022-09-29_11-07-52_W27_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/PPC/2022-09-30_10-49-46_W27_PPC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-09-07_14-18-59_W28_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-09-08_14-35-20_W28_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-09-09_12-27-23_W28_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-10-05_14-15-10_W28_PPC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-10-06_15-24-43_W28_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-10-07_11-56-15_W28_PPC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W29/PPC/2022-12-01_13-07-39_W29_PPC_L_2nd_AfterLED',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/PPC/2022-11-09_15-20-47_W30_PPC_L_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/PPC/2022-11-10_14-59-13_W30_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/PPC/2022-11-11_14-39-57_W30_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/PPC/2022-12-07_10-51-44_W30_PPC_R_1st_AfterLED'
            ]
    elif target_region == "PPC":
        depth_def = 1
        analysis_dir = [
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-09-29_12-26-13_done_W02_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-09-30_12-27-29_done_W02_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-10-01_12-28-17_done_W02_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-10-20_13-45-30_W02_PPC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-10-21_12-11-45_W02_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/PPC/2021-10-22_12-02-56_W02_PPC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/PPC/2021-11-17_11-43-49_W13_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/PPC/2022-01-21_12-17-30_W13_PPC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/PPC/2022-02-23_10-23-14_W14_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/PPC/2022-02-24_11-01-29_W14_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/PPC/2022-02-25_11-08-16_W14_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/PPC/2022-04-13_12-01-02_W14_PPC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/PPC/2022-04-14_11-18-41_W14_PPC_R_2nd_Not_Yet_Analyzed',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W23/PPC/2022-06-08_10-37-29_W23_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W23/PPC/2022-06-10_10-31-40_W23_PPC_L_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-07-27_10-53-31_W25_PPC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-07-28_10-44-00_W25_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-07-29_10-46-52_W25_PPC_R_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-09-28_16-51-08_W25_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-09-29_17-07-39_W25_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/PPC/2022-09-30_16-42-45_W25_PPC_L_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/PPC/2022-08-31_10-03-53_W27_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/PPC/2022-09-01_10-45-13_W27_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/PPC/2022-09-28_10-55-34_W27_PPC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/PPC/2022-09-29_11-07-52_W27_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/PPC/2022-09-30_10-49-46_W27_PPC_R_3rd',

            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-09-07_14-18-59_W28_PPC_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-09-08_14-35-20_W28_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-09-09_12-27-23_W28_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-10-05_14-15-10_W28_PPC_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-10-06_15-24-43_W28_PPC_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/PPC/2022-10-07_11-56-15_W28_PPC_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W29/PPC/2022-12-01_13-07-39_W29_PPC_L_2nd_AfterLED',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/PPC/2022-11-09_15-20-47_W30_PPC_L_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/PPC/2022-11-10_14-59-13_W30_PPC_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/PPC/2022-11-11_14-39-57_W30_PPC_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/PPC/2022-12-07_10-51-44_W30_PPC_R_1st_AfterLED'
            ]
    elif target_region == "STR":
        depth_def = 2
        analysis_dir = [
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/STR/2021-11-10_11-13-50_W02_str_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/STR/2021-11-11_11-08-44_W02_str_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/STR/2021-11-12_11-13-56_W02_str_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/STR/2022-02-16_11-31-42_W13_str_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/STR/2022-02-17_11-29-59_W13_str_R_2nd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/STR/2022-03-30_13-45-36_W14_STR_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/STR/2022-03-31_14-17-45_W14_STR_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/STR/2022-04-01_12-56-06_W14_STR_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/STR/2022-04-06_12-12-44_W14_STR_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/STR/2022-04-08_11-29-46_W14_STR_R_2nd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-12_17-26-39_W25_str_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-13_18-01-03_W25_str_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-14_15-34-06_W25_str_R_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-19_17-23-31_W25_str_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-20_16-28-06_W25_str_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-21_17-37-59_W25_str_L_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/STR/2022-10-12_11-41-25_W27_str_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/STR/2022-10-13_11-40-08_W27_str_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/STR/2022-10-26_11-02-28_W27_str_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/STR/2022-10-27_11-15-53_W27_str_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/STR/2022-10-28_10-47-59_W27_str_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/STR/2022-11-09_11-23-05_W28_str_L_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/STR/2022-11-10_11-31-23_W28_str_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/STR/2022-11-24_11-19-16_W28_str_R_2nd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/STR/2022-11-25_11-37-34_W28_str_R_3rd_AfterLED',
                
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/STR/2022-11-22_14-42-00_W30_str_L_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/STR/2022-11-24_14-34-46_W30_str_L_2nd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/STR/2022-12-26_11-12-40_W30_str_R_1st_after_LED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/STR/2022-12-27_13-26-50_W30_str_R_2nd_after_LED'
            ]
    
    elif target_region == "M1":
        depth_def = 1
        analysis_dir = [
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/STR/2021-11-10_11-13-50_W02_str_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/STR/2021-11-11_11-08-44_W02_str_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W02/STR/2021-11-12_11-13-56_W02_str_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/STR/2022-02-16_11-31-42_W13_str_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W13/STR/2022-02-17_11-29-59_W13_str_R_2nd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/STR/2022-03-30_13-45-36_W14_STR_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/STR/2022-03-31_14-17-45_W14_STR_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/STR/2022-04-01_12-56-06_W14_STR_L_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/STR/2022-04-06_12-12-44_W14_STR_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W14/STR/2022-04-08_11-29-46_W14_STR_R_2nd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-12_17-26-39_W25_str_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-13_18-01-03_W25_str_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-14_15-34-06_W25_str_R_3rd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-19_17-23-31_W25_str_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-20_16-28-06_W25_str_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W25/STR/2022-10-21_17-37-59_W25_str_L_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/STR/2022-10-12_11-41-25_W27_str_L_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/STR/2022-10-13_11-40-08_W27_str_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/STR/2022-10-26_11-02-28_W27_str_R_1st',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/STR/2022-10-27_11-15-53_W27_str_R_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W27/STR/2022-10-28_10-47-59_W27_str_R_3rd',
            
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/STR/2022-11-09_11-23-05_W28_str_L_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/STR/2022-11-10_11-31-23_W28_str_L_2nd',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/STR/2022-11-24_11-19-16_W28_str_R_2nd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W28/STR/2022-11-25_11-37-34_W28_str_R_3rd_AfterLED',
                
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/STR/2022-11-22_14-42-00_W30_str_L_1st_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/STR/2022-11-24_14-34-46_W30_str_L_2nd_AfterLED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/STR/2022-12-26_11-12-40_W30_str_R_1st_after_LED',
            'D:/Wang_data_from_Aki/Zigzag_repeat_Ephys/E_phys/zigzag/W30/STR/2022-12-27_13-26-50_W30_str_R_2nd_after_LED'
            ]

    return analysis_dir, depth_def