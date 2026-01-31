# imports 
import requests 
from bs4 import BeautifulSoup
import pandas as pd 

url = 'https://en.wikipedia.org/wiki/Machine_learning'# url of my choice
response = requests.get(url)
# checks if the request was succesful
if response.status_code ==200:
    print('succesful')
else:
    print ('unsuccesfull')    
# now we have to parse the html document using bs4
soup = BeautifulSoup(response.content, 'html.parser')#resposne.content is the raw data we get from the website , htlm parser is use to convert that
print (soup.title.text)

table =soup.find('table',{'id' :'data-table'})# we ask the soup for the tabel , and for the specific  id that is data tablw

rows =table.find_all('tr')#tr stands for the table row
data= []
for row in rows :
    cols= row.find_all('td')
    cols= [col.text.strips() for col in cols ]
    data.append(cols)

df= pd.DataFrame(data, columns=['columns1','columns2','columns3'])

print(df)

df.to_csv('scrappy_data.csv',index=False)