#include <bits/stdc++.h>
using namespace std;

int main () 
{
    int t; cin >> t;
    while(t--)
    {
        int n; cin >> n;
        int digits = 0;
        while(n>0)
        {
            n = n/10;
            digits++;
        }
        long long y = pow(10, digits)+1;
        cout << y << endl;
    }
    return 0;
}