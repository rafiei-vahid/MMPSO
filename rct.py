def rct(DP, BulkDeni):
    
    import numpy as np
    txt = "{:2.6f}"
    f=open(DP+"/NJMOD.rct","w") 

    f.write("'ISOTHM,IREACT,NCRXNDATA,NVRXNDATA,ISOLVER,IRCTOP -----------------------------'"+"\n"
             '1 10 2 0 1 0'+"\n"
             'Bulk density'+"\n"
             '0 '+txt.format(BulkDeni[0])+ "\n"
              "Sorption parameters"+"\n"
            '0 0.0'+'\t'+'partition coefficient for NO3 (linear sorption)'+'\n'
            '0 1.0'+'\t'+'partition coefficient for P (linear sorption)'+'\n'
            
             '0 0.0'+'\t'+'second parameter for NO3 (not used for linear sorption)'+'\n'
             '0 0.0'+'\t'+'second parameter for P (not used for linear sorption)'+'\n'
             'Spatially Constant Values for reaction rates'+'\n'
              +txt.format(BulkDeni[1])+ "\t"+ "kden"+'\n'
             "10.00"+"\t"+"kno3")
    f.close()