#include<iostream>
#include<queue>
using namespace std;
int main(){
    queue<int>j;
    j.push(1);
    j.push(2);
    j.push(3);
    while(!j.empty()){
        cout<<j.front();
        j.pop();
    }
    return 0;
}