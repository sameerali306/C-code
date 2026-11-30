#include<iostream>
using namespace std;
int main(){
  int number;
  cout<<"enter a number :";
  cin>>number;
  int i=2;
  while (i<=number-1)
  {
    if (number%i !=0)
    {
        i+=1;
    }
    
    
}
cout<<"the "<<number<<" is prime...";
  
   

}