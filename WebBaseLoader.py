from langchain_community.document_loaders import WebBaseLoader
url='https://www.flipkart.com/vivo-t5x-5g-star-silver-128-gb/p/itm7da8aa253e72b?pid=MOBHH69NRE6PHFBH&lid=LSTMOBHH69NRE6PHFBHJHMXME&marketplace=FLIPKART&q=mobiles&store=tyy%2F4io&srno=s_1_1&otracker=AS_Query_TrendingAutoSuggest_1_0_na_na_na&otracker1=AS_Query_TrendingAutoSuggest_1_0_na_na_na&fm=organic&iid=en_LSnbuYGtg6PyPqOsK2iDwJRl5S97XpY-AfZjLep2tFEc6tgsigc7TOFELkQADOa62IUnfcKeo6rreHbsgaNVi_UFjCTyOHoHZs-Z5_PS_w0%3D&ppt=hp&ppn=homepage&ssid=822i6xqmwg0000001775645197024&qH=eb4af0bf07c16429&ov_redirect=true'

loader = WebBaseLoader(
    url
)

docs = loader.load()
print(docs[0])