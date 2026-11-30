#include<iostream>
using namespace std;
int main(){
   int num;
   cout<<"enter a numeber :";
   cin>>num;
   int sum=0;
   int count=1;
   while (count<=num)
   {
      sum +=count;
      count++;
      
   }
   cout<<"the sum of the number are :"<<sum;
   

}