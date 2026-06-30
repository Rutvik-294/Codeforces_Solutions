#include <bits/stdc++.h>
using namespace std;

int main() 
{
    int t; cin >> t;
    while(t--)
    {
        int a,b; cin >> a >> b;
        int x = b/a;
        if (x==2) cout << "NO"<<endl;
        else cout << "YES"<< endl;
    }
    return 0;
}
