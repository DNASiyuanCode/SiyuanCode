#include<bits/stdc++.h>
typedef long long LL;
using namespace std;
/**
 * @brief 
 * 
 * @param cnt the counter for each character
 * @param _gamma alphabet size
 * @param p the p space, 2 when binary
 * @return int 
 */
int huffman(vector<LL> cnt, int _gamma, int p){
    priority_queue< pair<LL, int> > pq;
    vector<int> signal, from;
    int _gamma_ = _gamma;
    while ((_gamma_ -1)%(p-1)!=0){
        cnt.push_back(0);
        ++_gamma_ ;
    }
    signal.resize(_gamma_*2,-1);
    from.resize(_gamma_*2,-1);
    for (int i=0;i<_gamma_;++i){
        pq.push(pair<LL, int>(-cnt[i],i));
    }
    int step = _gamma_;
    while (pq.size()>=p){
        LL cumCnt = 0;
        for (int i=0;i<p;++i){
            printf("%d ",pq.top().first);
            from[pq.top().second]=step;
            signal[pq.top().second]=i; 
            cumCnt += pq.top().first;
            pq.pop();
        }
        printf("\n");
        pq.push(pair<LL,int>(cumCnt, step));
        ++step;
    }
    for (int i=0;i<_gamma_;++i){
        vector<int> ans;
        int j = i;
        while (j != step-1){
            ans.push_back(signal[j]);
            j = from[j];
        }
        printf("%d %lld ",i,cnt[i]);
        for (int k=ans.size()-1;k>=0;--k){
            printf("%d",ans[k]);
        }
        printf("\n");
    }
    return 0;
}

inline bool isWord(const char c){
    return (c>='a' && c<='z') || (c>='A' && c<='Z');
}
inline bool isSmall(const char c){
    return (c>='a' && c<='z');
}

class WordParser{
    public:
    char * buffer;
    FILE * f;
    
    WordParser(const char * filename,int buffersize = 1000){
        buffer = new char [buffersize];
        f = fopen(filename, "rb");
    }
    string parse(){
        int p = 0;
        char c;
        bool start=false;
        while (fscanf(f,"%c",&c)!=EOF){
            if (!start && isWord(c)) start = true;
            if (start && !isWord(c)) break;
            if (start) {
                if (isSmall(c)) c += 'A'-'a';
                buffer[p++] = c;
            }
        }
        buffer[p] = 0;
        return string(buffer);
    }
    
    
    ~WordParser(){
        delete [] buffer;
    }
};

int solve1(){
    vector<LL> h;
    h.push_back(4);
    h.push_back(5);
    h.push_back(5);
    h.push_back(3);
    h.push_back(3);
    // h.push_back(0);
    h.push_back(10);
    h.push_back(10);
    h.push_back(10);
    //14 6 10 10 10
    huffman(h,8,3);

}

int solve2(){
    WordParser a("../hamlet.txt");
    FILE * fout = fopen("hamlet.text","wb");
    for (string s = a.parse(); s != ""; s = a.parse()){
        // fprintf(stderr,"[%s]",s.c_str());
        fprintf(fout, "%s ",s.c_str());
    }
}

int solve3(){
    map<string, int> mp;
    vector<LL> count;
    vector<int> book;
    WordParser a("./hamlet.text");
    for (string s = a.parse(); s != ""; s = a.parse()){
        if (mp.count(s)==0){
            mp[s] = mp.size();
            count.push_back(1);
        } else{
            ++count[mp[s]];
        }
        book.push_back(mp[s]);
    }
    for (map<string,int>::iterator it = mp.begin();it!=mp.end();++it){
        printf("%s:%d\n",it->first.c_str(),count[it->second]);
    }
    huffman(count,count.size(),2);
    
}



int main(){
    solve3();
}