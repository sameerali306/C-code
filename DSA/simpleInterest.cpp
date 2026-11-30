#include<iostream>
using namespace std;
int main(){
    int principle;
    cout<<"enter a principle :";
    cin>>principle;
    int rate;
    cout<<"enter a rate :";
    cin>>rate;
    int time;
    cout<<"enter a time :";
    cin>>time;

    int simpleInterest=principle*rate*time;
    cout<<"Your simple interest is :"<<simpleInterest;
    return 0;

}