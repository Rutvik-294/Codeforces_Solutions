#include <bits/stdc++.h>
#include <string>

using namespace std;

int main () 
{
    int t; cin >> t;
    while(t--)
    {   
        int n; cin >> n ;
        vector<int> a(n);
        for(int &x:a) cin >> x;
        vector<int> b(n);
        for(int &x:b) cin >> x;
        long long net = 0;
        int i =0;
        while(net>=0 && i<n) 
        {
            if(a[i]<b[i]) net += (b[i]-a[i]);
            if(a[i]>b[i]) net -= (a[i]-b[i]);
            i++;
        }
        if(i==n && net>=0) cout << "YES" << endl;
        else cout << "NO" << endl;
    }
    return 0;
}
