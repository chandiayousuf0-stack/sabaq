//version o.3
#include <iostream>
using namespace std;
int main(){
cout<<"KHUSH AMDEED YUNUS SHOP"<<endl;
double apple,mango;
cout<< "apple price:"<<endl;
cin>>apple;
cout<< "mango price:"<<endl;
cin>>mango;
double total_bill = apple+mango;
int paka_bill = (int)total_bill;
cout<<"total_bill= :"<<paka_bill<<endl;
double cash;
cout<<"cash given ?:"<<endl;
cin>>cash;
cout<<"Baqi Wapas = "<< (cash-paka_bill);
return 0;
}
