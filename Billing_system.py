from tkinter import *
from tkinter import messagebox
import random

def save_bill():
    global billnumber
    result = messagebox.askyesno('Confirm','Do you want to save the bill?')
    if result:
        bill_content=textarea.get(1.0,END)
        file=open(f'bills/{billnumber}.txt','w')
        file.write(bill_content)
        file.close()
        messagebox.showinfo('Success',f'{billnumber}is saved successfully')
        billnumber=random.randint(500,1000)

billnumber=random.randint(500,1000)      
  
def bill_area():
    try:
        totalbill  # check if total() was run
    except NameError:
        messagebox.showerror('Error', 'Please click the Total button first!')
        return

    textarea.delete(1.0, END)

    if nameEntry.get()=='' or phoneEntry.get()=='':
        messagebox.showerror('Error','Customer Detail Are Required')
        return
    elif cosmeticspriceEntry.get()=='' and grocerypriceEntry.get()=='' and  colddrinkpriceEntry.get()=='':
        messagebox.showerror('Error','No Products are selected')
        return
    elif cosmeticspriceEntry.get()=='0 Rs' and grocerypriceEntry.get()=='0 Rs' and colddrinkpriceEntry.get()=='0 Rs':
        messagebox.showerror('Error','No Products are selected')
        return

    else:
        textarea.insert(END,'\t\t**Welcome customer**\n')
        textarea.insert(END,f'\nBill Number: {billnumber}\n')
        textarea.insert(END,f'\nCustomer Name :{nameEntry.get()}\n')
        textarea.insert(END,f'\nCustomer Phone Number:{phoneEntry.get()}\n')
        textarea.insert(END,'\n=======================================================')
        textarea.insert(END,'Product\t\t\tQuantity\t\t\tPrice')
        textarea.insert(END,'\n=======================================================')
        if bathsoapEntry.get()!='0':
            textarea.insert(END,f'\nBath Soap\t\t\t{bathsoapEntry.get()}\t\t\t{soapprice}Rs')
        if hairsprayEntry.get()!='0':
            textarea.insert(END,f'\nHair Spray\t\t\t{hairsprayEntry.get()}\t\t\t{hairsprayprice}Rs')
        if hairgelEntry.get()!='0':
            textarea.insert(END,f'\nHair GEL\t\t\t{hairgelEntry.get()}\t\t\t{hairgelprice}Rs')
        if facecreamEntry.get()!='0':
            textarea.insert(END,f'\nFace Creame\t\t\t{facecreamEntry.get()}\t\t\t{facecreamprice}Rs')
        if facewashEntry.get()!='0':
            textarea.insert(END,f'\nFace Wash\t\t\t{facewashEntry.get()}\t\t\t{facewashprice}Rs')
        if bodylotionEntry.get()!='0':
            textarea.insert(END,f'\nBody Lotion\t\t\t{bodylotionEntry.get()}\t\t\t{bodylotionprice}Rs')

        if riceEntry.get()!='0':
            textarea.insert(END,f'\nRice\t\t\t{riceEntry.get()}\t\t\t{riceprice}Rs')
        if daalEntry.get()!='0':
            textarea.insert(END,f'\nDaal\t\t\t{daalEntry.get()}\t\t\t{daalprice}Rs')
        if oilEntry.get()!='0':
            textarea.insert(END,f'\noill\t\t\t{oilEntry.get()}\t\t\t{oilprice}Rs')
        if sugarEntry.get()!='0':
            textarea.insert(END,f'\nSugar\t\t\t{sugarEntry.get()}\t\t\t{sugarprice}Rs')
        if teaEntry.get()!='0':
            textarea.insert(END,f'\nTea\t\t\t{sugarEntry.get()}\t\t\t{sugarprice}Rs')
        if wheatEntry.get()!='0':
            textarea.insert(END,f'\nWheat\t\t\t{wheatEntry.get()}\t\t\t{wheatprice}Rs')
          
        if maazaEntry.get()!='0':
            textarea.insert(END,f'\nMaaza\t\t\t{maazaEntry.get()}\t\t\t{maazaprice}Rs')
        if frootiEntry.get()!='0':
            textarea.insert(END,f'\nfrooti\t\t\t{frootiEntry.get()}\t\t\t{frootprice}Rs')
        if dewEntry.get()!='0':
            textarea.insert(END,f'\nDew\t\t\t{dewEntry.get()}\t\t\t{dewprice}Rs')
        if pepsiEntry.get()!='0':
            textarea.insert(END,f'\nPepsi\t\t\t{pepsiEntry.get()}\t\t\t{pepsiprice}Rs')
        if spriteEntry.get()!='0':
            textarea.insert(END,f'\nSprite\t\t\t{spriteEntry.get()}\t\t\t{spriteprice}Rs')
        if cococolaEntry.get()!='0':
            textarea.insert(END,f'\nCococola\t\t\t{cococolaEntry.get()}\t\t\t{cococolaprice}Rs')         
        textarea.insert(END,'\n-------------------------------------------------------')
        
        if cosmetictaxEntry.get()!='0.0 Rs':
            textarea.insert(END,f'\nCosmetic Tax\t\t\t\t{cosmetictaxEntry.get()}')
        if grocerytaxEntry.get()!='0.0 Rs':
            textarea.insert(END,f'\nGrocery Tax\t\t\t\t{grocerytaxEntry.get()}')
        if colddrinktaxEntry.get()!='0.0 Rs':
            textarea.insert(END,f'\nColdDrink Tax\t\t\t\t{colddrinktaxEntry.get()}')
        
        textarea.insert(END,f'\n\nTotal Bill \t\t\t\t {totalbill}')
        textarea.insert(END,'\n-------------------------------------------------------')
        save_bill()
#functionality part
def total():
    global soapprice,hairsprayprice,facecreamprice,hairgelprice, bodylotionprice,facewashprice
    global riceprice,daalprice,oilprice,sugarprice,teaprice, wheatprice
    global maazaprice,frootprice,dewprice,pepsiprice, spriteprice,cococolaprice
    global totalbill
    #cosmetics price calculation
    soapprice=int(bathsoapEntry.get())*20
    facecreamprice=int(facecreamEntry.get())*50
    facewashprice=int(facewashEntry.get())*100
    hairsprayprice=int(hairsprayEntry.get())*150
    hairgelprice=int(hairgelEntry.get())*80
    bodylotionprice=int(bodylotionEntry.get())*60

   
    totalcosmeticprice =soapprice + facecreamprice + facewashprice + hairsprayprice + hairgelprice + bodylotionprice
    cosmeticspriceEntry.delete(0,END)
    cosmeticspriceEntry.insert(0,f'{totalcosmeticprice} Rs')
    cosmetictax=totalcosmeticprice*0.12
    cosmetictaxEntry.delete(0,END)
    cosmetictaxEntry.insert(0,str(cosmetictax)+ 'Rs')

#grocery price calculation
    riceprice=int(riceEntry.get())*30
    daalprice=int(daalEntry.get())*100
    oilprice=int(oilEntry.get())*120
    sugarprice=int(sugarEntry.get())*50
    teaprice=int(teaEntry.get())*140
    wheatprice=int(wheatEntry.get())*80
    
    totalgroceryprice =riceprice+ daalprice+oilprice+sugarprice+teaprice + wheatprice
    grocerypriceEntry.delete(0,END)
    grocerypriceEntry.insert(0,f'{totalgroceryprice} Rs')
    grocerytax=totalgroceryprice*0.05
    grocerytaxEntry.delete(0,END)
    grocerytaxEntry.insert(0,f'{grocerytax} Rs')

#drink price calculation
    maazaprice=int(maazaEntry.get()) * 50
    frootprice=int(frootiEntry.get())*20
    dewprice=int(dewEntry.get())*30
    pepsiprice=int(pepsiEntry.get())*20
    spriteprice=int(spriteEntry.get())*45
    cococolaprice=int(cococolaEntry.get())*90

    totaldrinksprice = maazaprice+frootprice+ dewprice+pepsiprice+ spriteprice+cococolaprice
    colddrinkpriceEntry.delete(0,END)
    colddrinkpriceEntry.insert(0,f'{totaldrinksprice} Rs')
    colddrinkstax=totaldrinksprice*0.12
    colddrinktaxEntry.delete(0,END)
    colddrinktaxEntry.insert(0,f'{colddrinkstax} Rs')

    totalbill=totalcosmeticprice + totalgroceryprice + totaldrinksprice + cosmetictax + grocerytax + colddrinkstax
    


#GUI PART
root=Tk()
root.title('Retail Billing System')
root.geometry('1270x685')
root.iconbitmap('icon.ico')
headlineLable = Label(root,text='Retail Billing System',font=('times new roman',34,'bold')
                      ,bg='gray20',fg='gold',bd=12,relief=GROOVE)
headlineLable.pack(fill=X,pady=15)

customer_details_frame=LabelFrame(root,text='Customer Details',font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='gold',bd=8,relief=GROOVE)
customer_details_frame.pack(fill=X)



nameLable=Label(customer_details_frame,text='Name',font=('time new roman',20,'bold')
                                  ,bg='gray20',fg='white')
nameLable.grid(row=0,column=0,padx=20)

nameEntry=Entry(customer_details_frame,font=('arial',15),bd=7,width=18)
nameEntry.grid(row=0,column=1,padx=8)


phoneLable=Label(customer_details_frame,text='Phone Number',font=('time new roman',20,'bold')
                                  ,bg='gray20',fg='white')
phoneLable.grid(row=0,column=2,padx=20,pady=2)

phoneEntry=Entry(customer_details_frame,font=('arial',15),bd=7,width=18)
phoneEntry.grid(row=0,column=3,padx=8)


billnumberLable=Label(customer_details_frame,text='Bill Number',font=('time new roman',20,'bold')
                                  ,bg='gray20',fg='white')
billnumberLable.grid(row=0,column=4,padx=20,pady=2)

billnumberEntry=Entry(customer_details_frame,font=('arial',15),bd=7,width=18)
billnumberEntry.grid(row=0,column=5,padx=8)


searchButton=Button(customer_details_frame,text='SEARCH',font=('arial',15,'bold'),bd=7)
searchButton.grid(row=0,column=6,padx=20,pady=8)


productsFrame=Frame(root)
productsFrame.pack(fill=X,pady=10)
cosmeticsFrame=LabelFrame(productsFrame,text='Cosmetics',font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='gold',bd=8,relief=GROOVE)
cosmeticsFrame.grid(row=0,column=0)

bathsoapLable=Label(cosmeticsFrame,text="Bath soap",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
bathsoapLable.grid(row=0,column=0,pady=9,padx=20)

bathsoapEntry=Entry(cosmeticsFrame,font=('times new roman',15,'bold'),bd=5,width=10)
bathsoapEntry.grid(row=0,column=1,pady=9,padx=20)
bathsoapEntry.insert(0,0)

facecreamLable=Label(cosmeticsFrame,text="Face cream",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
facecreamLable.grid(row=1,column=0,pady=9,padx=20)

facecreamEntry=Entry(cosmeticsFrame,font=('times new roman',15,'bold'),bd=5,width=10)
facecreamEntry.grid(row=1,column=1,pady=9,padx=20)
facecreamEntry.insert(0,0)

facewashLable=Label(cosmeticsFrame,text="Face wash",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
facewashLable.grid(row=2,column=0,pady=9,padx=20)

facewashEntry=Entry(cosmeticsFrame,font=('times new roman',15,'bold'),bd=5,width=10)
facewashEntry.grid(row=2,column=1 ,pady=9,padx=20)
facewashEntry.insert(0,0)

hairsprayLable=Label(cosmeticsFrame,text="Hair spary",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
hairsprayLable.grid(row=3,column=0,pady=9,padx=20)

hairsprayEntry=Entry(cosmeticsFrame,font=('times new roman',15,'bold'),bd=5,width=10)
hairsprayEntry.grid(row=3,column=1,pady=9,padx=20)
hairsprayEntry.insert(0,0)

hairgelLable=Label(cosmeticsFrame,text="Hair Gel",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
hairgelLable.grid(row=4,column=0,pady=9,padx=20)

hairgelEntry=Entry(cosmeticsFrame,font=('times new roman',15,'bold'),bd=5,width=10)
hairgelEntry.grid(row=4,column=1,pady=9,padx=20)
hairgelEntry.insert(0,0)

bodylotionLable=Label(cosmeticsFrame,text="Body Lotion",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
bodylotionLable.grid(row=5,column=0,pady=9,padx=20)

bodylotionEntry=Entry(cosmeticsFrame,font=('times new roman',15,'bold'),bd=5,width=10)
bodylotionEntry.grid(row=5,column=1,pady=9,padx=20,sticky='w')
bodylotionEntry.insert(0,0)


groceryFrame=LabelFrame(productsFrame,text='Grocery',font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='gold',bd=8,relief=GROOVE)
groceryFrame.grid(row=0,column=1)

riceLable=Label(groceryFrame,text="Rice",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
riceLable.grid(row=0,column=0,pady=9,padx=20)
riceEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),bd=5,width=10)
riceEntry.grid(row=0,column=1,pady=9,padx=20,sticky='w')
riceEntry.insert(0,0)

oilLable=Label(groceryFrame,text="Oil",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
oilLable.grid(row=1,column=0,pady=9,padx=20,sticky='w')
oilEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),bd=5,width=10)
oilEntry.grid(row=1,column=1,pady=9,padx=20,sticky='w')
oilEntry.insert(0,0)

daalLable=Label(groceryFrame,text="Daal",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
daalLable.grid(row=2,column=0,pady=9,padx=20,sticky='w')
daalEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),bd=5,width=10)
daalEntry.grid(row=2,column=1,pady=9,padx=20,sticky='w')
daalEntry.insert(0,0)

wheatLable=Label(groceryFrame,text="Wheat",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
wheatLable.grid(row=3,column=0,pady=9,padx=20,sticky='w')
wheatEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),bd=5,width=10)
wheatEntry.grid(row=3,column=1,pady=9,padx=20,sticky='w')
wheatEntry.insert(0,0)

sugarLable=Label(groceryFrame,text="Sugar",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
sugarLable.grid(row=4,column=0,pady=9,padx=20,sticky='w')
sugarEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),bd=5,width=10)
sugarEntry.grid(row=4,column=1,pady=9,padx=20,sticky='w')
sugarEntry.insert(0,0)

teaLable=Label(groceryFrame,text="Tea",font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='white')
teaLable.grid(row=5,column=0,pady=9,padx=20,sticky='w')
teaEntry=Entry(groceryFrame,font=('times new roman',15,'bold'),bd=5,width=10)
teaEntry.grid(row=5,column=1,pady=9,padx=20,sticky='w')
teaEntry.insert(0,0)



colddrinkFrame=LabelFrame(productsFrame,text='Cold Drinks',font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='gold',bd=8,relief=GROOVE)
colddrinkFrame.grid(row=0,column=2)

maazaLable=Label(colddrinkFrame,text="Maaza",font=('time new roman',15,'bold'),bg='gray20',fg='white')
maazaLable.grid(row=0,column=0,pady=9,padx=20)
maazaEntry=Entry(colddrinkFrame,font=('times new roman',15,'bold'),bd=5,width=10)
maazaEntry.grid(row=0,column=2,pady=9,padx=20,sticky='w')
maazaEntry.insert(0,0)

pepsiLable=Label(colddrinkFrame,text="Pepsi",font=('time new roman',15,'bold'),bg='gray20',fg='white')
pepsiLable.grid(row=1,column=0,pady=9,padx=20)
pepsiEntry=Entry(colddrinkFrame,font=('times new roman',15,'bold'),bd=5,width=10)
pepsiEntry.grid(row=1,column=2,pady=9,padx=20,sticky='w')
pepsiEntry.insert(0,0)

spriteLable=Label(colddrinkFrame,text="Sprite",font=('time new roman',15,'bold'),bg='gray20',fg='white')
spriteLable.grid(row=2,column=0,pady=9,padx=20)
spriteEntry=Entry(colddrinkFrame,font=('times new roman',15,'bold'),bd=5,width=10)
spriteEntry.grid(row=2,column=2,pady=9,padx=20,sticky='w')
spriteEntry.insert(0,0)

dewLable=Label(colddrinkFrame,text="Dew",font=('time new roman',15,'bold'),bg='gray20',fg='white')
dewLable.grid(row=3,column=0,pady=9,padx=20)
dewEntry=Entry(colddrinkFrame,font=('times new roman',15,'bold'),bd=5,width=10)
dewEntry.grid(row=3,column=2,pady=9,padx=20,sticky='w')
dewEntry.insert(0,0)

frootiLable=Label(colddrinkFrame,text="Frooti",font=('time new roman',15,'bold'),bg='gray20',fg='white')
frootiLable.grid(row=4,column=0,pady=9,padx=20)
frootiEntry=Entry(colddrinkFrame,font=('times new roman',15,'bold'),bd=5,width=10)
frootiEntry.grid(row=4,column=2,pady=9,padx=20,sticky='w')
frootiEntry.insert(0,0)

cococolaLable=Label(colddrinkFrame,text="Coco cola",font=('time new roman',15,'bold'),bg='gray20',fg='white')
cococolaLable.grid(row=5,column=0,pady=9,padx=20)
cococolaEntry=Entry(colddrinkFrame,font=('times new roman',15,'bold'),bd=5,width=10)
cococolaEntry.grid(row=5,column=2,pady=9,padx=20,sticky='w')
cococolaEntry.insert(0,0)

#FARME PART
billframe=Frame(productsFrame ,bd=8,relief=GROOVE)
billframe.grid(row=0,column=3,padx=20)

billareaLabel=Label(billframe,text='Bill Area',font=('time new roman',15,'bold'),bd=7,relief=GROOVE)
billareaLabel.pack(fill=X)

Scrollbar=Scrollbar(billframe,orient=VERTICAL)
Scrollbar.pack(side=RIGHT,fill=Y)
textarea=Text(billframe,height=18,width=55,yscrollcommand=Scrollbar.set)
textarea.pack()
Scrollbar.config(command=textarea.yview)


billmenuFrame=LabelFrame(root,text='Bill menu',font=('time new roman',15,'bold')
                                  ,bg='gray20',fg='gold',bd=8,relief=GROOVE)
billmenuFrame.pack()

cosmeticspriceLable=Label(billmenuFrame,text="Cosmetic Price",font=('time new roman',15,'bold'),bg='gray20',fg='white')
cosmeticspriceLable.grid(row=0,column=0,pady=9,padx=20,sticky='W')

cosmeticspriceEntry=Entry(billmenuFrame,font=('times new roman',15,'bold'),bd=5,width=10)
cosmeticspriceEntry.grid(row=0,column=1,pady=9,padx=20,sticky='w')


grocerypriceLable=Label(billmenuFrame,text="Grocery Price",font=('time new roman',15,'bold'),bg='gray20',fg='white')
grocerypriceLable.grid(row=1,column=0,pady=9,padx=20,sticky='W')

grocerypriceEntry=Entry(billmenuFrame,font=('times new roman',15,'bold'),bd=5,width=10)
grocerypriceEntry.grid(row=1,column=1,pady=9,padx=20,sticky='w')



colddrinkpriceLable=Label(billmenuFrame,text="Cold Drink Price",font=('time new roman',15,'bold'),bg='gray20',fg='white')
colddrinkpriceLable.grid(row=2,column=0,pady=9,padx=20,sticky='W')

colddrinkpriceEntry=Entry(billmenuFrame,font=('times new roman',15,'bold'),bd=5,width=10)
colddrinkpriceEntry.grid(row=2,column=1,pady=9,padx=20,sticky='w')

# TAX WALA PART
cosmetictaxLable=Label(billmenuFrame,text="Cosmetic Tax",font=('time new roman',15,'bold'),bg='gray20',fg='white')
cosmetictaxLable.grid(row=0,column=2,pady=9,padx=20,sticky='W')

cosmetictaxEntry=Entry(billmenuFrame,font=('times new roman',15,'bold'),bd=5,width=10)
cosmetictaxEntry.grid(row=0,column=3,pady=9,padx=20,sticky='w')

grocerytaxLable=Label(billmenuFrame,text="Grocery Tax",font=('time new roman',15,'bold'),bg='gray20',fg='white')
grocerytaxLable.grid(row=1,column=2,pady=9,padx=20,sticky='W')

grocerytaxEntry=Entry(billmenuFrame,font=('times new roman',15,'bold'),bd=5,width=10)
grocerytaxEntry.grid(row=1,column=3,pady=9,padx=20,sticky='w')

colddrinktaxLable=Label(billmenuFrame,text="Cold Drink Tax",font=('time new roman',15,'bold'),bg='gray20',fg='white')
colddrinktaxLable.grid(row=2,column=2,pady=9,padx=20,sticky='W')

colddrinktaxEntry=Entry(billmenuFrame,font=('times new roman',15,'bold'),bd=5,width=10)
colddrinktaxEntry.grid(row=2,column=3,pady=9,padx=20,sticky='w')

buttonframe=Frame(billmenuFrame,bd=8,relief=GROOVE)
buttonframe.grid(row=0,column=4,rowspan=3)

totalButton=Button(buttonframe,text='Total',font=('arial',16,'bold'),bg='gray20',fg='white'
                   ,bd=5,width=8,pady=10,command=total)
totalButton.grid(row=0,column=0,padx=5,pady=20)

billButton=Button(buttonframe,text='Bill',font=('arial',16,'bold'),bg='gray20',fg='white'
                   ,bd=5,width=8,pady=10,command=bill_area)
billButton.grid(row=0,column=1,padx=5,pady=20)

root.mainloop() 

