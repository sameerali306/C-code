#include<iostream>
using namespace std;
int main(){
  int number;
  cout<<"enter a number :";
  cin>>number;
  int i=2;
  while (i<=number-1)
  {
    if (number%i ==0)
    {
      cout<<"non prime";
      i +=1;
      return 0;
    }else{
      i +=1;
    
    
  }
  
};

cout<<"the is prime...";
return 0;
  
   

}