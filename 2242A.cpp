#include <bits/stdc++.h>
using namespace std;

int main () 
{
    int t; cin >> t;
    while(t--)
    {
        int k; cin >> k;
        int cnt = 0;
        vector<int> c(k);
        for(int &x : c) 
        {
            cin >> x;
            if (x > 2) cnt ++;
        }
        if(k==1) 
        {
            if (cnt == 1) cout << "YES" << endl; 
            else cout << "NO" << endl;
        }
        else
        {
            if(cnt > 1) cout << "YES" << endl;
            else cout << "NO" << endl;
        }
    }
    return 0;
}
