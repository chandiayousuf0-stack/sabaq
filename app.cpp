//version o.3
#include <iostream>
using namespace std;
int main(){
cout<<"KHUSH AMDEED YUNUS SHOP"<<endl;
double apple,mango;
cin>>apple;
cin>>mango;
cout<<"apple price = "<<apple <<endl;
cout<<"mango price = "<<mango<<endl;
double total_bill = apple+mango;
int paka_bill = (int)total_bill;
cout<<"total_bill= :"<<paka_bill<<endl;
double cash;
cin>>cash;
cout<<"cash = "<<cash <<endl;
cout<<"Baqi Wapas = "<< (cash-paka_bill);
return 0;
}
