#include<iostream>
using namespace std;
class student{
    public:
    string name;
     int marks;

    student(){
        name="sameer ali";
        marks=30;
        display();
    } 
    void display(){
        cout<<"the name of the student is :"<<name<<endl;
        cout<<"the marks of the student is :"<<marks<<endl;
    }


};

int main(){
    student s1;

}