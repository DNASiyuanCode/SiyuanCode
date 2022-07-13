#include<bits/stdc++.h>
typedef long long LL;
using namespace std;
class Huffman{
    public:

    vector<LL> cnt;
    int _gamma,p,_gamma_,step;
    vector<string> encoder;
    map<string,int> decoder;
    vector<int> signal, from;
    
    /**
     * @brief 
     * 
     * @param cnt counters for occurance
     * @param _gamma alphabet size
     * @param p 2 for binary
     * @return int 
     */
    int huffman(){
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
                // printf("%d ",pq.top().first);
                from[pq.top().second]=step;
                signal[pq.top().second]=i; 
                cumCnt += pq.top().first;
                pq.pop();
            }
            // printf("\n");
            pq.push(pair<LL,int>(cumCnt, step));
            ++step;
        }
        this->from = from;
        this->signal = signal;
        this->step = step;
        this->_gamma_ = _gamma_;
        encodeAll();
        return 0;
    }

    /**
     * @brief Set the Cnt object
     * 
     * @param cnt 
     * @return int 
     */
    int setCnt(vector<LL> cnt){
        this->cnt = cnt;
        return 0;
    }
    
    /**
     * @brief Set the Gamma object
     * 
     * @param _gamma 
     * @return int 
     */
    int setGamma(int _gamma){
        this->_gamma = _gamma;
        return 0;
    }
    
    /**
     * @brief 
     * 
     * @param p 
     * @return int 
     */
    int setP(int p){
        this->p = p;
        return 0;
    }
    
    int encodeAll(){
        encoder.resize(_gamma);
        for (int i=0;i<_gamma;++i){
            string s = encode(i);
            encoder[i] = s;
            decoder[s] = i;
        }
    }

    string encode(int i){
        vector<int> ans;
        string ans0="";
        int j = i;
        while (j != step-1){
            ans.push_back(signal[j]);
            j = from[j];
        }
        // printf("%d %lld ",i,cnt[i]);
        for (int k=ans.size()-1;k>=0;--k){
            ans0 += '0'+ans[k];
        }
        return ans0;
        // printf("[%s]\n",ans0.c_str());
    }
    
    int saveDict(vector<string> word){
        FILE *f = fopen("dict.txt","wb");
        for (int i=0;i<_gamma;++i){
            fprintf(f,"%s %s\n",word[i].c_str(),encoder[i].c_str());
        }
        fclose(f);
    }

    string decode(string str, vector<string> word){
        string ans;
        while (str!=""){
            map<std::string, int>::iterator it = decoder.upper_bound(str);
            --it;
            // if (it == decoder.end()) printf("fail[%s]\n",str.c_str());
            int i = it->second;
            string sub = it->first;
            // printf("%d\n",i);
            // printf("%s ",sub.c_str());
            ans = ans + word[i] + " ";
            // printf("%s \n",word[i].c_str());
            str = str.substr(sub.length());
        }
        
        return ans;
    }
};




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
    map<string, int> mp;
    vector<LL> count;
    vector<int> book;
    vector<string> word;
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
    int getCounter(){
        map<string, int> mp;
        vector<LL> count;
        vector<int> book;
        for (string s = parse(); s != ""; s = parse()){
            if (mp.count(s)==0){
                mp[s] = mp.size();
                word.push_back(s);
                count.push_back(1);
            } else{
                ++count[mp[s]];
            }
            book.push_back(mp[s]);
        }
        this->mp = mp;
        this->count = count;
        this->book = book;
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
    // huffman(h,8,3);

}

int solve2(){
    WordParser a("../hamlet.txt");
    FILE * fout = fopen("hamlet.text","wb");
    for (string s = a.parse(); s != ""; s = a.parse()){
        // fprintf(stderr,"[%s]",s.c_str());
        fprintf(fout, "%s ",s.c_str());
    }
    fclose(fout);
}

int solve3(){
    WordParser a("./hamlet.text");
    a.getCounter();
    for (map<string,int>::iterator it = a.mp.begin();it!=a.mp.end();++it){
        // printf("%s:%d\n",it->first.c_str(),a.count[it->second]);
    }
    Huffman h;
    h.setCnt(a.count);
    h.setGamma(a.count.size());
    h.setP(2);
    h.huffman();
    string ans = "";
    for (int i=0;i<a.book.size();++i){
        // printf("%s",h.encoder[a.book[i]].c_str());
        ans += h.encoder[a.book[i]];
    }
    h.saveDict(a.word);
    string decoded = h.decode(ans,a.word);
    printf("%s",decoded.c_str());
    return 0;
}

