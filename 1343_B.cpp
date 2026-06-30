#include <bits/stdc++.h>
using namespace std;

void solve() {
    int n; cin >> n ;
    if (n%4 != 0) 
    {
        cout<<"NO"<<endl;
    }
    else 
    {   
        cout << "YES"<< endl;
        for (int i =2;i<=n;i+=2)
        {
            cout << i << " ";
        }
        for (int i=1;i<=n-3;i+=2)
        {
            cout << i << " ";
        }
        cout << (1.5*n-1) << endl;
    }
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int t;
    cin >> t;
    while (t--) solve();
    
    return 0;
}