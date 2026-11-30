#include<iostream>
using namespace std;
int main()
{
    int a=400;
    int b=50;
    int c=10;
    if (a>b and a>c)
    {
        cout<<"the number "<<a <<"is greater"<<endl;
    } else if(a<b && b>c){
        cout<<"the number "<<b<<"is greater"<<endl;
    } else{
        cout<<"the number "<<c<<"is greater"<<endl;
    }
    
    
} // namespace std;
