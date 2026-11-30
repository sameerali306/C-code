#include<iostream>
using namespace std;
int main(){
    int number=4;
    int i=number;
    int factorial=1;
    while(i>0){
        factorial *=i;
        i--;

    }
    cout<<"the factorial of "<<number <<" is "<<factorial;
}